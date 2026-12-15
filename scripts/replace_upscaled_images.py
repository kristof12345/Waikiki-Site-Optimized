#!/usr/bin/env python3
"""
replace_upscaled_images.py

Checks the configured compare directory (default: "/Volumes/Samsung X5 SSD/AI/Compare")
for newly upscaled "-U.jpg" / "-X.jpg" counterparts of site images and copies any new
ones into the site images directory. Normalizes any "-U-X.jpg" or "-X-U.jpg" files
to "-X.jpg", then scans the images directory for upscaled/enhanced files ending with
"-U.jpg" or "-X.jpg", identifies their matching original or lower-priority references
in HTML files, and replaces those references with the highest-priority variant.
The "-U" rule is stronger than "-X": if both "-U" and "-X" exist for the same
base image, "-U.jpg" is used (and any "-X.jpg" reference is also upgraded to "-U.jpg").
At the end of the run, regenerates all `content/Reports/*-detailed-non-u-images-report.md`
reports so they stay synchronized with the HTML pages and images on disk.

Usage Examples:
  # Normal execution: copy new upscaled images, update HTML references, delete superseded originals, and update reports
  python3 scripts/replace_upscaled_images.py

  # Dry-run preview: see what will be copied, updated, and deleted without writing to disk
  python3 scripts/replace_upscaled_images.py --dry-run

  # Keep old superseded images in the images/ folder instead of deleting them
  python3 scripts/replace_upscaled_images.py --no-delete-old
"""

import argparse
from collections import Counter
import html as html_lib
import os
import re
import shutil
import sys
import urllib.parse
from pathlib import Path

DEFAULT_COMPARE_DIR = "/Volumes/Samsung X5 SSD/AI/Compare"

def parse_args():
    parser = argparse.ArgumentParser(
        description="Find -U and -X images and replace their older references in HTML files (-U takes precedence over -X)."
    )
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    candidate_root = os.path.abspath(os.path.join(script_dir, ".."))
    if os.path.isdir(os.path.join(candidate_root, "images")):
        default_site_dir = candidate_root
    else:
        default_site_dir = "/Volumes/Samsung X5 SSD/Projektek/Site"

    parser.add_argument(
        "--site-dir",
        default=default_site_dir,
        help="Root directory of the website (default: %(default)s)",
    )
    parser.add_argument(
        "--images-dir",
        default=None,
        help="Path to the images directory (default: <site-dir>/images)",
    )
    parser.add_argument(
        "--compare-dir",
        default=DEFAULT_COMPARE_DIR,
        help="Directory to check for new upscaled images to copy into images-dir (default: %(default)s)",
    )
    parser.add_argument(
        "-n",
        "--dry-run",
        action="store_true",
        help="Preview changes without modifying any files",
    )
    parser.add_argument(
        "--delete-old",
        action=argparse.BooleanOptionalAction,
        default=False, #Enable to delete old superseded images
        help="Delete the old superseded image files from disk if they exist (default: enabled; use --no-delete-old to keep them)",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Print verbose details for every scanned file",
    )
    return parser.parse_args()


def normalize_double_suffix_images(images_dir: str, dry_run: bool):
    """
    Finds any files ending with '-U-X.jpg' or '-X-U.jpg' in images_dir and
    renames them to '-X.jpg' so they are treated as plain '-X' variants.
    Returns: (x_bases_added, double_suffix_by_base)
    """
    x_bases_added = set()
    double_suffix_by_base = {}

    if not os.path.isdir(images_dir):
        return x_bases_added, double_suffix_by_base

    double_entries = []
    for entry in sorted(os.listdir(images_dir)):
        if entry.startswith("."):
            continue
        entry_path = os.path.join(images_dir, entry)
        if not os.path.isfile(entry_path):
            continue
        if entry.endswith("-U-X.jpg") or entry.endswith("-X-U.jpg"):
            double_entries.append(entry)

    if not double_entries:
        return x_bases_added, double_suffix_by_base

    print(f"Found {len(double_entries)} double-suffix ('-U-X' / '-X-U') image(s) to normalize:")
    claimed_targets = set()

    for entry in double_entries:
        base = entry[:-8]
        new_name = f"{base}-X.jpg"
        old_path = os.path.join(images_dir, entry)
        new_path = os.path.join(images_dir, new_name)

        double_suffix_by_base.setdefault(base, []).append(entry)
        x_bases_added.add(base)

        if os.path.exists(new_path) or new_name in claimed_targets:
            print(f"  [Skipped rename] {entry} -> {new_name} (target already exists)")
            continue

        claimed_targets.add(new_name)
        if dry_run:
            print(f"  [Would rename] {entry} -> {new_name}")
        else:
            try:
                os.rename(old_path, new_path)
                print(f"  [Renamed] {entry} -> {new_name}")
            except Exception as e:
                print(f"  Error renaming {entry} -> {new_name}: {e}", file=sys.stderr)

    print()
    return x_bases_added, double_suffix_by_base


def sync_upscaled_from_compare(
    compare_dir: str, images_dir: str, html_files: list, dry_run: bool
):
    """
    Checks compare_dir for new upscaled ('-U.jpg' / '-X.jpg') images whose
    original ('<base>.jpg' or '<base>-X.jpg') exists in images_dir or is
    referenced in the site's HTML files, and copies them into images_dir.
    Existing files in images_dir are never overwritten.
    Returns the list of copied (or would-copy in dry-run) filenames.
    """
    if not compare_dir:
        return []
    if not os.path.isdir(compare_dir):
        print(f"Compare directory not found (skipping): {compare_dir}\n")
        return []
    if not os.path.isdir(images_dir):
        print(f"Error: Images directory not found: {images_dir}", file=sys.stderr)
        return []

    existing_images = {
        entry
        for entry in os.listdir(images_dir)
        if not entry.startswith(".")
        and os.path.isfile(os.path.join(images_dir, entry))
    }

    compare_u = {}
    compare_x = {}
    for entry in sorted(os.listdir(compare_dir)):
        if entry.startswith("."):
            continue
        entry_path = os.path.join(compare_dir, entry)
        if not os.path.isfile(entry_path):
            continue
        if entry.endswith("-U.jpg"):
            compare_u[entry[:-6]] = entry
        elif entry.endswith("-X.jpg"):
            compare_x[entry[:-6]] = entry

    candidates = []
    for base, u_name in sorted(compare_u.items()):
        if u_name not in existing_images:
            candidates.append((base, u_name))
    for base, x_name in sorted(compare_x.items()):
        if (
            base not in compare_u
            and f"{base}-U.jpg" not in existing_images
            and x_name not in existing_images
        ):
            candidates.append((base, x_name))

    matched = []
    unresolved = []
    for base, target_name in candidates:
        if f"{base}.jpg" in existing_images or f"{base}-X.jpg" in existing_images:
            matched.append(target_name)
        else:
            unresolved.append((base, target_name))

    # Also check if any remaining candidate's original is referenced in HTML
    if unresolved and html_files:
        combined_html = []
        for html_file in html_files:
            try:
                with open(html_file, "r", encoding="utf-8") as f:
                    combined_html.append(f.read())
            except Exception:
                continue
        all_html_text = "\n".join(combined_html)
        for base, target_name in unresolved:
            if (
                f"{base}.jpg" in all_html_text
                or f"{base}-X.jpg" in all_html_text
                or target_name in all_html_text
            ):
                matched.append(target_name)

    matched.sort()
    print(f"Checking compare directory for new upscaled images: {compare_dir}")
    if not matched:
        print("  No new matching upscaled images to copy.\n")
        return []

    copied = []
    for filename in matched:
        src = os.path.join(compare_dir, filename)
        dst = os.path.join(images_dir, filename)
        if dry_run:
            print(f"  [Would copy] {filename}")
            copied.append(filename)
        else:
            try:
                shutil.copy2(src, dst)
                print(f"  [Copied] {filename}")
                copied.append(filename)
            except Exception as e:
                print(f"  Error copying {filename}: {e}", file=sys.stderr)

    action_word = "would be copied" if dry_run else "copied"
    print(f"Compare sync: {len(copied)} new upscaled image(s) {action_word}.\n")
    return copied


def get_u_mapping(
    images_dir: str,
    extra_x_bases=None,
    double_suffix_by_base=None,
    extra_files=None,
):
    """
    Finds all files ending with '-U.jpg' or '-X.jpg' in images_dir.
    '-U.jpg' takes precedence over '-X.jpg'.
    Returns a dict: { old_filename: target_filename }
    """
    if not os.path.isdir(images_dir):
        print(f"Error: Images directory not found: {images_dir}", file=sys.stderr)
        return {}

    u_bases = set()
    x_bases = set(extra_x_bases or ())

    extra_set = set(extra_files or ())
    all_entries = sorted(set(os.listdir(images_dir)) | extra_set)

    for entry in all_entries:
        if entry.startswith("."):
            continue
        if entry not in extra_set:
            entry_path = os.path.join(images_dir, entry)
            if not os.path.isfile(entry_path):
                continue

        if entry.endswith("-U-X.jpg") or entry.endswith("-X-U.jpg"):
            continue
        elif entry.endswith("-U.jpg"):
            u_bases.add(entry[:-6])
        elif entry.endswith("-X.jpg"):
            x_bases.add(entry[:-6])

    mapping = {}

    # -X rule (applied only when -U does not exist)
    for base in sorted(x_bases):
        if base not in u_bases:
            mapping[f"{base}.jpg"] = f"{base}-X.jpg"

    # -U rule is stronger: overrides base.jpg and also upgrades base-X.jpg -> base-U.jpg
    for base in sorted(u_bases):
        target = f"{base}-U.jpg"
        mapping[f"{base}.jpg"] = target
        mapping[f"{base}-X.jpg"] = target

    # Map any HTML references to old '-U-X.jpg' / '-X-U.jpg' names to the winning target
    if double_suffix_by_base:
        for base, old_names in sorted(double_suffix_by_base.items()):
            target = f"{base}-U.jpg" if base in u_bases else f"{base}-X.jpg"
            for old_name in old_names:
                mapping[old_name] = target

    return mapping


def find_html_files(site_dir: str):
    """Find all .html files in site_dir, excluding hidden directories and node_modules."""
    html_files = []
    for root, dirs, files in os.walk(site_dir):
        # Exclude hidden directories like .git and dependency directories
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != "node_modules"]
        for f in files:
            if f.endswith(".html") and not f.startswith("."):
                html_files.append(os.path.join(root, f))
    html_files.sort()
    return html_files


def replace_references_in_text(content: str, mapping: dict):
    """
    Replaces references to orig_name with u_name in content.
    Returns: (new_content, list of replacements details)
    """
    replacements_done = []
    new_content = content

    for orig_name, u_name in mapping.items():
        # Candidate search targets: literal original name and URL-quoted name
        targets = [orig_name]
        encoded_name = urllib.parse.quote(orig_name)
        if encoded_name != orig_name:
            targets.append(encoded_name)

        for target in targets:
            if target not in new_content:
                continue
            encoded_u = urllib.parse.quote(u_name) if target == encoded_name else u_name
            # Regex lookbehind and lookahead to match boundaries around URL/path segments
            pattern = re.compile(
                r'(?<=[\/"\'\(=\s])' + re.escape(target) + r'(?=["\'#?\)\s,;>]|$)'
            )

            matches = list(pattern.finditer(new_content))
            if matches:
                replacements_done.append((orig_name, u_name, len(matches)))
                new_content = pattern.sub(encoded_u, new_content)

    return new_content, replacements_done

_SECTION_OR_IMG_RE = re.compile(
    r'<h2\b[^>]*class="[^"]*section-title[^"]*"[^>]*>(.*?)</h2>|<img\b[^>]*\bsrc="([^"]+)"',
    re.S | re.I,
)

def _is_u_image(rel_path: str) -> bool:
    return os.path.splitext(rel_path)[0].endswith("-U")

def _is_x_image(rel_path: str) -> bool:
    return os.path.splitext(rel_path)[0].endswith("-X")

def _fmt_count(total: int, unique: int) -> str:
    return f"{total}" if total == unique else f"{total} ({unique} unique)"

def _has_u_counterpart_on_disk(site_dir: str, rel_path: str) -> bool:
    stem, ext = os.path.splitext(rel_path)
    candidates = [f"{stem}-U{ext}"]
    if stem.endswith("-X"):
        candidates.append(f"{stem[:-2]}-U{ext}")
    return any(os.path.isfile(os.path.join(site_dir, c)) for c in candidates)

def extract_content_images(html_text: str):
    """
    Extract content image references (`../images/...` and `../generated/...`)
    in page order along with their enclosing section title.
    Returns: (list of (rel_path, section_title), logo_svg_img_count)
    """
    images = []
    logo_svg_count = 0
    current_section = "Hero"

    for match in _SECTION_OR_IMG_RE.finditer(html_text):
        heading_html = match.group(1)
        if heading_html is not None:
            clean = re.sub(r"<[^>]+>", "", html_lib.unescape(heading_html))
            current_section = " ".join(clean.split()) or current_section
            continue

        src = match.group(2)
        if src == "../icons/logo.svg":
            logo_svg_count += 1
        elif src.startswith("../images/") or src.startswith("../generated/"):
            images.append((src[3:], current_section))

    return images, logo_svg_count

def _classify_non_u_pattern(rel_path: str, has_generated: bool):
    """
    Returns (sort_order, group_key, summary_label, breakdown_heading_prefix)
    matching the existing report conventions.
    """
    if rel_path.startswith("images/UniversalUpscaler_"):
        label = "`images/UniversalUpscaler_*.jpg`" if has_generated else "`UniversalUpscaler_*.jpg`"
        return (0, "images/UniversalUpscaler_", f"{label} (without `-U`)", f"{label} without `-U`")
    if rel_path.startswith("images/image-"):
        label = "`images/image-*.jpg`" if has_generated else "`image-*.jpg`"
        return (1, "images/image-", f"{label} (without `-U`)", f"{label} without `-U`")
    if rel_path.startswith("images/"):
        label = "`images/` other filenames" if has_generated else "other `images/` filenames"
        return (2, "images/other", f"{label} (without `-U`)", f"{label} without `-U`")
    if rel_path.startswith("generated/"):
        parts = rel_path.split("/")
        subdir = parts[1] if len(parts) > 2 else ""
        label = f"`generated/{subdir}/*`" if subdir else "`generated/*`"
        return (3, f"generated/{subdir}", f"{label} (without `-U`)", f"{label} without `-U`")
    return (4, "other", "Other filenames (without `-U`)", "Other filenames without `-U`")

def build_non_u_report(site_dir: str, page_name: str, en_html: str, hu_html: str) -> str:
    """Build the markdown content for a `*-detailed-non-u-images-report.md` file."""
    en_imgs, en_logo_count = extract_content_images(en_html)
    hu_imgs, hu_logo_count = extract_content_images(hu_html)

    en_paths = [p for p, _ in en_imgs]
    hu_paths = [p for p, _ in hu_imgs]
    is_identical = en_paths == hu_paths

    if is_identical:
        primary_locale = "en"
        primary_imgs = en_imgs
        other_path_set = set(hu_paths)
        parity_text = f"Identical (same {len(en_imgs)} images in identical order)"
    else:
        if len(hu_imgs) >= len(en_imgs):
            primary_locale, other_locale = "hu", "en"
            primary_imgs = hu_imgs
            other_path_set = set(en_paths)
        else:
            primary_locale, other_locale = "en", "hu"
            primary_imgs = en_imgs
            other_path_set = set(hu_paths)

        hu_u = sum(1 for p in hu_paths if _is_u_image(p))
        hu_non_u = len(hu_paths) - hu_u
        en_u = sum(1 for p in en_paths if _is_u_image(p))
        en_non_u = len(en_paths) - en_u

        en_set, hu_set = set(en_paths), set(hu_paths)
        if en_set <= hu_set:
            subset_note = "All `en/` images are a subset of `hu/`."
        elif hu_set <= en_set:
            subset_note = "All `hu/` images are a subset of `en/`."
        else:
            subset_note = "Both locales contain unique images."

        parity_text = (
            f"**Mismatch** — `hu/` has {len(hu_paths)} ({hu_non_u} non-`-U`, {hu_u} `-U`); "
            f"`en/` has {len(en_paths)} ({en_non_u} non-`-U`, {en_u} `-U`). {subset_note}"
        )

    all_paths = [p for p, _ in primary_imgs]
    u_paths = [p for p in all_paths if _is_u_image(p)]
    non_u_entries = [(p, sec) for p, sec in primary_imgs if not _is_u_image(p)]
    non_u_paths = [p for p, _ in non_u_entries]

    total_refs = len(all_paths)
    unique_total = len(set(all_paths))
    u_total = len(u_paths)
    u_unique = len(set(u_paths))
    non_u_total = len(non_u_paths)
    non_u_unique_list = list(dict.fromkeys(non_u_paths))
    non_u_unique = len(non_u_unique_list)

    has_generated = any(p.startswith("generated/") for p in all_paths)

    # Group non-U images by filename pattern in deterministic order
    groups = {}
    group_first_seen = {}
    for idx, (rel_path, _) in enumerate(non_u_entries):
        sort_order, key, summary_label, heading_prefix = _classify_non_u_pattern(
            rel_path, has_generated
        )
        if key not in groups:
            groups[key] = {
                "sort_order": sort_order,
                "first_seen": idx,
                "summary_label": summary_label,
                "heading_prefix": heading_prefix,
                "paths": [],
            }
            group_first_seen[key] = idx
        groups[key]["paths"].append(rel_path)

    ordered_groups = sorted(
        groups.values(), key=lambda g: (g["sort_order"], g["first_seen"])
    )

    x_paths = [p for p in non_u_paths if _is_x_image(p)]
    plain_paths = [p for p in non_u_paths if not _is_x_image(p)]

    # Disk checks on unique non-U files
    missing_on_disk = [
        p for p in non_u_unique_list if not os.path.isfile(os.path.join(site_dir, p))
    ]
    u_counterparts_on_disk = [
        p for p in non_u_unique_list if _has_u_counterpart_on_disk(site_dir, p)
    ]

    non_u_counts = Counter(non_u_paths)
    dup_counts = [c for c in non_u_counts.values() if c > 1]

    lines = [
        f"# Non-`-U` Images Report: `{page_name}`",
        "",
        f"Audit of image files referenced on `en/{page_name}` and `hu/{page_name}` whose filename stem does **not** end with `-U`.",
        "",
        "## Summary",
        "",
        "| Metric | Count |",
        "| :--- | ---: |",
    ]

    if has_generated:
        lines.append(
            f"| Total content image references (`../images/` and `../generated/`) | {_fmt_count(total_refs, unique_total)} |"
        )
    else:
        lines.append(
            f"| Total content image references (`../images/`) | {_fmt_count(total_refs, unique_total)} |"
        )

    lines.append(f"| Images ending with `-U` | {_fmt_count(u_total, u_unique)} |")
    lines.append(
        f"| **Images NOT ending with `-U`** | **{_fmt_count(non_u_total, non_u_unique)}** |"
    )

    for g in ordered_groups:
        g_paths = g["paths"]
        g_unique = len(set(g_paths))
        lines.append(f"| — {g['summary_label']} | {_fmt_count(len(g_paths), g_unique)} |")

    if x_paths:
        lines.append(f"| — Ending with `-X` | {_fmt_count(len(x_paths), len(set(x_paths)))} |")
        lines.append(
            f"| — Without `-U` or `-X` suffix | {_fmt_count(len(plain_paths), len(set(plain_paths)))} |"
        )

    lines.append(f"| Locale parity (`en/` vs `hu/`) | {parity_text} |")
    lines.append("")

    logo_count = en_logo_count or hu_logo_count or 3
    outside_label = "outside content folders" if has_generated else "outside `../images/`"
    disk_loc = "exist on disk" if has_generated else "exist on disk in `images/`"
    if has_generated or non_u_total != non_u_unique:
        file_desc = f"{non_u_unique} unique non-`-U` content image files"
    else:
        file_desc = f"{non_u_unique} content image files"

    if not missing_on_disk:
        disk_sentence = f"All {file_desc} listed below {disk_loc}"
    else:
        present = non_u_unique - len(missing_on_disk)
        disk_sentence = (
            f"{present} of {file_desc} listed below {disk_loc} "
            f"({len(missing_on_disk)} missing on disk)"
        )

    if not u_counterparts_on_disk:
        u_sentence = "and none currently have a `-U` counterpart file on disk."
    else:
        u_sentence = (
            f"and {len(u_counterparts_on_disk)} currently have a `-U` counterpart file on disk."
        )

    note = (
        f"> **Note on non-content assets:** Both pages also reference UI/branding icons "
        f"{outside_label}: `../icons/logo.svg` ({logo_count} `<img>` tags), "
        f"`../icons/favicon.ico`, and `../icons/logo-blue.png`. "
        f"{disk_sentence} {u_sentence}"
    )
    if dup_counts:
        times_word = "twice" if all(c == 2 for c in dup_counts) else "multiple times"
        note += f" Note: {len(dup_counts)} file(s) are referenced {times_word} on the page."

    lines.append(note)
    lines.append("")
    lines.append("## Complete List (Page Order)")
    lines.append("")

    col_label = "Path" if has_generated else "Filename"
    if is_identical:
        lines.append(f"| # | {col_label} | Section |")
        lines.append("| ---: | :--- | :--- |")
        for idx, (rel_path, section) in enumerate(non_u_entries, 1):
            display_path = rel_path if has_generated else os.path.basename(rel_path)
            lines.append(f"| {idx} | `{display_path}` | {section} |")
    else:
        other_locale = "en" if primary_locale == "hu" else "hu"
        lines.append(
            f"Listed in `{primary_locale}/` page order (the superset locale; `Locales` indicates whether the image also appears on `{other_locale}/`)."
        )
        lines.append("")
        lines.append(f"| # | {col_label} | Section ({primary_locale.upper()}) | Locales |")
        lines.append("| ---: | :--- | :--- | :--- |")
        for idx, (rel_path, section) in enumerate(non_u_entries, 1):
            display_path = rel_path if has_generated else os.path.basename(rel_path)
            locales_str = (
                f"{primary_locale}, {other_locale}"
                if rel_path in other_path_set
                else primary_locale
            )
            lines.append(f"| {idx} | `{display_path}` | {section} | {locales_str} |")

    lines.append("")
    lines.append("## Breakdown by Filename Pattern")

    for g in ordered_groups:
        g_paths = g["paths"]
        g_unique_list = list(dict.fromkeys(g_paths))
        g_unique = len(g_unique_list)
        if len(g_paths) != g_unique:
            count_label = f"{g_unique} unique files" if g_unique != 1 else "1 unique file"
        else:
            count_label = f"{g_unique} files" if g_unique != 1 else "1 file"
        lines.append("")
        lines.append(f"### {g['heading_prefix']} ({count_label})")
        lines.append("")
        for p in g_unique_list:
            lines.append(f"- `{p}`")

    return "\n".join(lines) + "\n"


def update_detailed_non_u_reports(
    site_dir: str, dry_run: bool, html_overrides: dict | None = None
):
    """
    Regenerate all `content/Reports/*-detailed-non-u-images-report.md` files
    for every `*-detailed.html` page present in `en/` or `hu/`.
    """
    en_dir = os.path.join(site_dir, "en")
    hu_dir = os.path.join(site_dir, "hu")
    reports_dir = os.path.join(site_dir, "content", "Reports")

    page_names = set()
    for locale_dir in (en_dir, hu_dir):
        if os.path.isdir(locale_dir):
            for entry in os.listdir(locale_dir):
                if entry.endswith("-detailed.html") and not entry.startswith("."):
                    page_names.add(entry)

    if not page_names:
        print("\nNo '*-detailed.html' pages found; skipping non-U image reports.")
        return

    overrides = html_overrides or {}
    print("\nUpdating detailed non-`-U` image reports...")

    updated_count = 0
    unchanged_count = 0

    for page_name in sorted(page_names):
        en_path = os.path.join(en_dir, page_name)
        hu_path = os.path.join(hu_dir, page_name)

        en_html = overrides.get(en_path)
        if en_html is None and os.path.isfile(en_path):
            with open(en_path, "r", encoding="utf-8") as f:
                en_html = f.read()
        en_html = en_html or ""

        hu_html = overrides.get(hu_path)
        if hu_html is None and os.path.isfile(hu_path):
            with open(hu_path, "r", encoding="utf-8") as f:
                hu_html = f.read()
        hu_html = hu_html or ""

        report_stem = os.path.splitext(page_name)[0]
        report_path = os.path.join(reports_dir, f"{report_stem}-non-u-images-report.md")
        rel_report_path = os.path.relpath(report_path, site_dir)

        new_report = build_non_u_report(site_dir, page_name, en_html, hu_html)

        old_report = None
        if os.path.isfile(report_path):
            with open(report_path, "r", encoding="utf-8") as f:
                old_report = f.read()

        if new_report == old_report:
            unchanged_count += 1
            print(f"  [Unchanged] {rel_report_path}")
            continue

        updated_count += 1
        action = "Would update" if dry_run else "Updated"
        print(f"  [{action}] {rel_report_path}")
        if not dry_run:
            os.makedirs(reports_dir, exist_ok=True)
            with open(report_path, "w", encoding="utf-8") as f:
                f.write(new_report)

    action_word = "would be updated" if dry_run else "updated"
    print(
        f"Non-`-U` image reports: {updated_count} {action_word}, {unchanged_count} unchanged."
    )


def main():
    args = parse_args()
    site_dir = os.path.abspath(args.site_dir)
    images_dir = (
        os.path.abspath(args.images_dir)
        if args.images_dir
        else os.path.join(site_dir, "images")
    )

    compare_dir = os.path.abspath(args.compare_dir) if args.compare_dir else None

    print(f"Site directory:    {site_dir}")
    print(f"Images directory:  {images_dir}")
    print(f"Compare directory: {compare_dir or '(disabled)'}")
    if args.dry_run:
        print("Mode:              DRY-RUN (no files will be modified)\n")
    else:
        print("Mode:              LIVE (files will be updated)\n")

    html_files = find_html_files(site_dir)
    copied_from_compare = sync_upscaled_from_compare(
        compare_dir, images_dir, html_files, dry_run=args.dry_run
    )
    extra_x_bases, double_suffix_by_base = normalize_double_suffix_images(
        images_dir, args.dry_run
    )

    mapping = get_u_mapping(
        images_dir,
        extra_x_bases=extra_x_bases,
        double_suffix_by_base=double_suffix_by_base,
        extra_files=copied_from_compare if args.dry_run else None,
    )
    html_overrides = {}

    if not mapping:
        print("No '-U' or '-X' images found in the images folder.")
    else:
        unique_targets = sorted(set(mapping.values()))
        print(f"Found {len(unique_targets)} '-U' / '-X' target image(s) ({len(mapping)} replacement rule(s)):")
        for orig_name, u_name in mapping.items():
            orig_exists = os.path.exists(os.path.join(images_dir, orig_name))
            status = "(original exists on disk)" if orig_exists else "(original not on disk)"
            print(f"  • {u_name}  -->  looking for '{orig_name}' {status}")
        print()

        print(f"Scanning {len(html_files)} HTML files for references...\n")

        total_replacements = 0
        updated_files_count = 0

        for html_file in html_files:
            rel_path = os.path.relpath(html_file, site_dir)
            try:
                with open(html_file, "r", encoding="utf-8") as f:
                    content = f.read()
            except Exception as e:
                print(f"Error reading {rel_path}: {e}", file=sys.stderr)
                continue

            new_content, file_replacements = replace_references_in_text(content, mapping)

            if file_replacements:
                updated_files_count += 1
                file_total = sum(count for _, _, count in file_replacements)
                total_replacements += file_total

                action = "Would update" if args.dry_run else "Updated"
                print(f"[{action}] {rel_path} ({file_total} occurrence(s)):")
                for orig, u_variant, count in file_replacements:
                    print(f"    - '{orig}' -> '{u_variant}' ({count}x)")

                if args.dry_run:
                    html_overrides[html_file] = new_content
                else:
                    try:
                        with open(html_file, "w", encoding="utf-8") as f:
                            f.write(new_content)
                    except Exception as e:
                        print(f"Error writing {rel_path}: {e}", file=sys.stderr)

        print("\n" + "=" * 50)
        print("SUMMARY")
        print("=" * 50)
        print(f"'-U'/'-X' target images:     {len(unique_targets)}")
        print(f"Replacement rules checked:   {len(mapping)}")
        print(f"HTML files scanned:          {len(html_files)}")
        print(f"HTML files with references:  {updated_files_count}")
        print(f"Total references replaced:   {total_replacements}")

        # Delete old superseded image files unless disabled via --no-delete-old
        if args.delete_old:
            print("\nChecking original files for deletion...")
            deleted_count = 0
            for orig_name in mapping.keys():
                orig_path = os.path.join(images_dir, orig_name)
                if os.path.exists(orig_path):
                    if args.dry_run:
                        print(f"  [Would delete] {orig_name}")
                        deleted_count += 1
                    else:
                        try:
                            os.remove(orig_path)
                            print(f"  [Deleted] {orig_name}")
                            deleted_count += 1
                        except Exception as e:
                            print(f"  Error deleting {orig_name}: {e}", file=sys.stderr)
                elif args.verbose:
                    print(f"  [Skipped] {orig_name} (does not exist on disk)")
            action = "Would delete" if args.dry_run else "Deleted"
            print(f"{action} {deleted_count} old image file(s).")

    update_detailed_non_u_reports(
        site_dir, dry_run=args.dry_run, html_overrides=html_overrides
    )

    print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
