#!/usr/bin/env python3
"""
Generate museum-grade realistic SVG illustrations for space-research.html.
Generates:
1. icons/space/station-en.svg & station-hu.svg (1160x520) - WNSS Orbital Complex
2. icons/space/corridor-en.svg & corridor-hu.svg (1160x480) - Earth-Moon-Mars Interplanetary Corridor
Links standalone SVGs into en/space-research.html and hu/space-research.html via <img> tags.
"""

from __future__ import annotations

import math
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

OUT_DIR = ROOT / "icons" / "space"


def n(val):
    if isinstance(val, (int,)):
        return str(val)
    return f"{val:.1f}".rstrip("0").rstrip(".")


def el(tag, **attrs):
    kvs = []
    for k, v in attrs.items():
        if v is None:
            continue
        attr_name = k.rstrip("_").replace("_", "-")
        kvs.append(f'{attr_name}="{v}"')
    attr_str = " " + " ".join(kvs) if kvs else ""
    return f"<{tag}{attr_str} />"


def g(children, **attrs):
    kvs = []
    for k, v in attrs.items():
        if v is None:
            continue
        attr_name = k.rstrip("_").replace("_", "-")
        kvs.append(f'{attr_name}="{v}"')
    attr_str = " " + " ".join(kvs) if kvs else ""
    inner = "\n".join(children) if isinstance(children, list) else str(children)
    return f"<g{attr_str}>\n{inner}\n</g>"


# ==============================================================================
# 1. WNSS ORBITAL COMPLEX SVG (1160 x 520)
# ==============================================================================
def build_station_svg(lang="en") -> str:
    pfx = "sr-st-en-" if lang == "en" else "sr-st-hu-"
    clip_id = "sr-clip1" if lang == "en" else "sr-hu-clip1"

    # Localized text labels
    if lang == "hu":
        hud_alt = "MAGASSÁG: 420.4 KM"
        hud_vel = "SEBESSÉG: 7.66 KM/S"
        hud_crew = "12 FŐ AKTÍV"
        hud_badge_l1 = "WSA ŰRÁLLOMÁS LOGISZTIKA"
        hud_badge_l2 = "NAPELEMES TELJESÍTMÉNY: 140 KW"
        hud_badge_r1 = "DOKKOLÓKAPUK: 6 AKTÍV"
        hud_badge_r2 = "AUTOMATIKUS KÖZELÍTÉSRE KÉSZ"
    else:
        hud_alt = "ALT: 420.4 KM"
        hud_vel = "VEL: 7.66 KM/S"
        hud_crew = "CREW: 12 NOMINAL"
        hud_badge_l1 = "WSA ORBITAL LOGISTICS"
        hud_badge_l2 = "SOLAR OUTPUT: 140 KW"
        hud_badge_r1 = "DOCKING PORTS: 6 ACTIVE"
        hud_badge_r2 = "RENDEZVOUS APPROACH READY"

    rng = random.Random(42)

    defs = f"""    <defs>
        <clipPath id="{clip_id}">
            <rect width="1160" height="520" />
        </clipPath>
        <clipPath id="{clip_id}-earth-limb">
            <path d="M-80,555 C260,390 900,390 1240,555 L1240,600 L-80,600 Z" />
        </clipPath>
        <style>
            @keyframes pulse-glow {{ 0%, 100% {{ opacity: 0.92; }} 50% {{ opacity: 1; }} }}
            @keyframes twinkle {{ 0%, 100% {{ opacity: 0.25; }} 50% {{ opacity: 1; }} }}
            @keyframes dash {{ to {{ stroke-dashoffset: -40; }} }}
            .twinkle {{ animation: twinkle 3.2s ease-in-out infinite; }}
            .twinkle:nth-of-type(2n) {{ animation-duration: 4.5s; animation-delay: 0.8s; }}
            .twinkle:nth-of-type(3n) {{ animation-duration: 2.8s; animation-delay: 1.5s; }}
            .pulse-glow {{ animation: pulse-glow 4s ease-in-out infinite; }}
            .dash {{ animation: dash 2.5s linear infinite; }}
            text {{ font-family: "Manrope", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
        </style>
        <radialGradient id="{pfx}space-bg" cx="45%" cy="22%" r="78%">
            <stop offset="0%" stop-color="#0b2033" />
            <stop offset="35%" stop-color="#05111c" />
            <stop offset="70%" stop-color="#02080e" />
            <stop offset="100%" stop-color="#010306" />
        </radialGradient>
        <radialGradient id="{pfx}nebula-teal" cx="30%" cy="22%" r="55%">
            <stop offset="0%" stop-color="#15575e" stop-opacity="0.30" />
            <stop offset="50%" stop-color="#0b3138" stop-opacity="0.14" />
            <stop offset="100%" stop-color="#02080e" stop-opacity="0" />
        </radialGradient>
        <radialGradient id="{pfx}nebula-blue" cx="76%" cy="28%" r="50%">
            <stop offset="0%" stop-color="#183f6b" stop-opacity="0.26" />
            <stop offset="60%" stop-color="#0c223d" stop-opacity="0.11" />
            <stop offset="100%" stop-color="#02080e" stop-opacity="0" />
        </radialGradient>
        <radialGradient id="{pfx}sun-glare" cx="15%" cy="12%" r="45%">
            <stop offset="0%" stop-color="#fff4d6" stop-opacity="0.18" />
            <stop offset="40%" stop-color="#6ba4d9" stop-opacity="0.06" />
            <stop offset="100%" stop-color="#02080e" stop-opacity="0" />
        </radialGradient>
        <linearGradient id="{pfx}earth-ocean" x1="0%" y1="0%" x2="100%" y2="35%">
            <stop offset="0%" stop-color="#0388cc" />
            <stop offset="22%" stop-color="#026aa7" />
            <stop offset="48%" stop-color="#084c78" />
            <stop offset="72%" stop-color="#072b47" />
            <stop offset="100%" stop-color="#020712" />
        </linearGradient>
        <radialGradient id="{pfx}ocean-specular" cx="30%" cy="445" r="240" gradientUnits="userSpaceOnUse">
            <stop offset="0%" stop-color="#bae6fd" stop-opacity="0.55" />
            <stop offset="35%" stop-color="#38bdf8" stop-opacity="0.25" />
            <stop offset="75%" stop-color="#0284c7" stop-opacity="0.06" />
            <stop offset="100%" stop-color="#0284c7" stop-opacity="0" />
        </radialGradient>
        <linearGradient id="{pfx}earth-terminator" x1="42%" y1="0%" x2="86%" y2="12%">
            <stop offset="0%" stop-color="#020614" stop-opacity="0" />
            <stop offset="28%" stop-color="#051329" stop-opacity="0.38" />
            <stop offset="58%" stop-color="#030917" stop-opacity="0.82" />
            <stop offset="100%" stop-color="#01030a" stop-opacity="0.97" />
        </linearGradient>
        <linearGradient id="{pfx}atmo-rim" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#7dd3fc" stop-opacity="0.85" />
            <stop offset="32%" stop-color="#e0f2fe" stop-opacity="0.98" />
            <stop offset="56%" stop-color="#38bdf8" stop-opacity="0.75" />
            <stop offset="75%" stop-color="#1d4ed8" stop-opacity="0.38" />
            <stop offset="100%" stop-color="#0f172a" stop-opacity="0.15" />
        </linearGradient>
        <linearGradient id="{pfx}hull-v" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#ffffff" />
            <stop offset="18%" stop-color="#eef5f7" />
            <stop offset="48%" stop-color="#cadce0" />
            <stop offset="78%" stop-color="#7f9ca6" />
            <stop offset="92%" stop-color="#435d66" />
            <stop offset="100%" stop-color="#5d8494" />
        </linearGradient>
        <linearGradient id="{pfx}hull-h" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#ffffff" />
            <stop offset="22%" stop-color="#e6f0f2" />
            <stop offset="55%" stop-color="#b8ced4" />
            <stop offset="85%" stop-color="#6c8994" />
            <stop offset="100%" stop-color="#3b525c" />
        </linearGradient>
        <linearGradient id="{pfx}hull-dark" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#68848f" />
            <stop offset="45%" stop-color="#3b5159" />
            <stop offset="85%" stop-color="#1c2b30" />
            <stop offset="100%" stop-color="#2c444e" />
        </linearGradient>
        <linearGradient id="{pfx}mli-gold" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#ffe89e" />
            <stop offset="25%" stop-color="#f5bc42" />
            <stop offset="60%" stop-color="#c4821a" />
            <stop offset="88%" stop-color="#784908" />
            <stop offset="100%" stop-color="#a86c14" />
        </linearGradient>
        <linearGradient id="{pfx}radiator-fin" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#ffffff" />
            <stop offset="35%" stop-color="#e3eff2" />
            <stop offset="70%" stop-color="#b0c8cf" />
            <stop offset="100%" stop-color="#75929c" />
        </linearGradient>
        <linearGradient id="{pfx}solar-panel" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#17386e" />
            <stop offset="25%" stop-color="#0f2852" />
            <stop offset="55%" stop-color="#1b4382" />
            <stop offset="80%" stop-color="#0a1b3b" />
            <stop offset="100%" stop-color="#051026" />
        </linearGradient>
        <linearGradient id="{pfx}solar-sheen" x1="0%" y1="0%" x2="100%" y2="25%">
            <stop offset="0%" stop-color="#ffe08a" stop-opacity="0.32" />
            <stop offset="35%" stop-color="#6ba4d9" stop-opacity="0.15" />
            <stop offset="70%" stop-color="#d99b26" stop-opacity="0.25" />
            <stop offset="100%" stop-color="#0a1936" stop-opacity="0.4" />
        </linearGradient>
        <pattern id="{pfx}pv-cells" width="11" height="8" patternUnits="userSpaceOnUse">
            <rect width="10.2" height="7.2" x="0.4" y="0.4" fill="none" stroke="#dfa438" stroke-width="0.45" stroke-opacity="0.65" />
            <line x1="5.5" y1="0.4" x2="5.5" y2="7.6" stroke="#7dd3fc" stroke-width="0.25" stroke-opacity="0.45" />
            <rect width="2" height="1.2" x="4.5" y="0.2" fill="#ffd57a" fill-opacity="0.55" />
        </pattern>
        <pattern id="{pfx}rad-grid" width="13" height="7" patternUnits="userSpaceOnUse">
            <rect width="12.2" height="6.2" x="0.4" y="0.4" fill="none" stroke="#698791" stroke-width="0.45" stroke-opacity="0.65" />
            <line x1="0.4" y1="3.5" x2="12.6" y2="3.5" stroke="#99b5bf" stroke-width="0.35" stroke-opacity="0.5" />
        </pattern>
        <filter id="{pfx}glow" x="-25%" y="-25%" width="150%" height="150%">
            <feGaussianBlur stdDeviation="3" result="blur" />
            <feComposite in="SourceGraphic" in2="blur" operator="over" />
        </filter>
    </defs>"""

    body = []
    # 1. Deep Space Canvas
    body.append(f'<rect width="1160" height="520" fill="url(#{pfx}space-bg)" />')
    body.append(f'<ellipse cx="320" cy="115" rx="380" ry="110" fill="url(#{pfx}nebula-teal)" />')
    body.append(f'<ellipse cx="880" cy="135" rx="340" ry="115" fill="url(#{pfx}nebula-blue)" />')
    body.append(f'<rect width="1160" height="360" fill="url(#{pfx}sun-glare)" />')

    # 2. Multi-magnitude Realistic Starfield with Twinkle
    stars = []
    bright_stars = [
        (45, 42, 1.5, "#ffffff"), (115, 110, 1.2, "#aed8f2"), (185, 55, 1.7, "#ffe8b8"),
        (275, 92, 1.2, "#ffffff"), (365, 38, 1.5, "#b8e2f8"), (455, 78, 1.3, "#ffffff"),
        (545, 32, 1.8, "#ffe0a0"), (635, 82, 1.2, "#ffffff"), (725, 36, 1.6, "#a8d8f8"),
        (815, 88, 1.2, "#ffffff"), (905, 45, 1.8, "#ffffff"), (995, 72, 1.3, "#ffdca0"),
        (1085, 40, 1.7, "#ffffff"), (75, 175, 1.2, "#aed8f2"), (235, 155, 1.4, "#ffffff"),
        (945, 165, 1.3, "#ffffff"), (1055, 185, 1.2, "#ffe2b0"), (1125, 120, 1.4, "#ffffff")
    ]
    for sx, sy, sr, scol in bright_stars:
        stars.append(f'<circle class="twinkle" cx="{sx}" cy="{sy}" r="{sr}" fill="{scol}" />')
    faint_stars = []
    for _ in range(110):
        fx = rng.uniform(10, 1150)
        fy = rng.uniform(10, 390)
        fr = rng.uniform(0.45, 0.95)
        faint_stars.append(f'<circle cx="{n(fx)}" cy="{n(fy)}" r="{n(fr)}" />')
    body.append('<g fill="#ffffff" opacity="0.62">\n' + "\n".join(faint_stars) + "\n</g>")
    body.append('<g>\n' + "\n".join(stars) + "\n</g>")

    # 3. Realistic Pure Vector Earth Curvature Below
    body.append('<!-- Pure Vector Earth Limb from LEO Orbit -->')
    # Outer high-altitude airglow halos behind the limb
    body.append('<path d="M-80,555 C260,390 900,390 1240,555" fill="none" stroke="#0284c7" stroke-width="36" opacity="0.14" />')
    body.append('<path d="M-80,555 C260,390 900,390 1240,555" fill="none" stroke="#38bdf8" stroke-width="20" opacity="0.22" />')
    body.append('<path d="M-80,555 C260,390 900,390 1240,555" fill="none" stroke="#7dd3fc" stroke-width="10" opacity="0.38" />')

    limb_clip = f"url(#{clip_id}-earth-limb)"
    earth_limb_elements = f"""    <g clip-path="{limb_clip}">
        <rect x="-80" y="380" width="1320" height="220" fill="url(#{pfx}earth-ocean)" />
        <ellipse cx="340" cy="450" rx="280" ry="70" fill="url(#{pfx}ocean-specular)" />
        <!-- Continental Shelf & Turquoise Atoll Reefs -->
        <path d="M25,495 C95,455 175,442 255,452 C295,457 315,472 285,488 C230,505 110,512 25,495 Z" fill="#0ea5e9" opacity="0.38" />
        <path d="M365,450 C435,430 535,432 615,458 C645,468 635,485 595,492 C510,498 425,480 365,450 Z" fill="#0ea5e9" opacity="0.32" />
        <path d="M300,468 C318,462 338,464 350,472 C338,478 315,476 300,468 Z" fill="#38bdf8" opacity="0.45" />
        <!-- Detailed Landmasses with Coastal Indentation & Topographic Relief -->
        <path d="M45,500 C85,472 135,455 188,452 C215,450 245,458 272,468 C285,474 275,486 252,492 C210,502 125,512 45,500 Z" fill="#14532d" opacity="0.88" />
        <path d="M72,496 C110,474 155,462 198,460 C225,459 248,468 235,478 C205,492 130,502 72,496 Z" fill="#15803d" opacity="0.72" />
        <path d="M115,485 C145,472 178,468 208,474 C192,484 152,490 115,485 Z" fill="#854d0e" opacity="0.45" />
        <path d="M388,456 C432,442 485,438 542,446 C575,451 605,464 622,476 C585,492 495,492 435,476 C410,470 395,463 388,456 Z" fill="#14532d" opacity="0.85" />
        <path d="M412,460 C455,447 502,446 548,455 C572,460 588,470 572,478 C532,486 462,482 412,460 Z" fill="#166534" opacity="0.75" />
        <path d="M455,458 C485,452 520,455 545,466 C518,472 482,468 455,458 Z" fill="#a16207" opacity="0.42" />
        <path d="M655,468 C715,452 795,456 875,485 C835,505 745,502 675,480 Z" fill="#1e3a2f" opacity="0.75" />
        <!-- Layered Frontal Cloud Systems & Cyclone Swirl -->
        <path d="M-30,485 C65,448 185,432 315,445 C275,456 195,452 115,468 C45,482 -5,492 -30,485 Z" fill="#e2e8f0" opacity="0.45" />
        <path d="M-20,482 C75,446 190,434 305,444 C255,452 175,448 95,466 C35,478 -5,486 -20,482 Z" fill="#ffffff" opacity="0.78" />
        <path d="M165,452 C265,424 395,422 525,444 C475,454 385,440 285,450 C225,456 185,458 165,452 Z" fill="#ffffff" opacity="0.72" />
        <path d="M215,444 C295,426 395,426 485,442 C435,446 345,436 255,446 Z" fill="#f8fafc" opacity="0.85" />
        <!-- Tropical Cyclone Spiral on Western Limb -->
        <path d="M235,462 C252,452 278,452 292,462 C282,470 262,472 248,466 C255,460 270,458 278,463 C270,467 258,466 255,462 Z" fill="#ffffff" opacity="0.82" />
        <ellipse cx="266" cy="462" rx="4.5" ry="2.2" fill="#0369a1" opacity="0.75" />
        <!-- High Cirrus & Terminator Cloud Wisps -->
        <path d="M445,452 C555,434 685,442 815,472 C755,480 655,462 555,462 C495,462 460,458 445,452 Z" fill="#f1f5f9" opacity="0.55" />
        <path d="M520,446 C610,436 710,444 795,466 C735,470 645,454 555,452 Z" fill="#ffffff" opacity="0.65" />
        <path d="M685,464 C745,454 815,460 885,480 C835,486 765,476 685,464 Z" fill="#cbd5e1" opacity="0.38" />
        <!-- Terminator Dusk Shadow Overlay -->
        <rect x="-80" y="380" width="1320" height="220" fill="url(#{pfx}earth-terminator)" />
        <!-- Night-Side Golden City Light Clusters & Highway Networks -->
        <g stroke="#f59e0b" stroke-width="0.6" opacity="0.55" fill="none">
            <path d="M725,480 L762,485 L798,476 L845,473 L882,467 L918,463 L952,471 L995,466 L1035,474" />
            <path d="M798,476 L822,491 L865,484 L918,463" />
            <path d="M882,467 L905,482 L952,471 L978,486" />
        </g>
        <g fill="#fde68a" opacity="0.92" filter="url(#{pfx}glow)">
            <circle cx="725" cy="480" r="1.4" />
            <circle cx="742" cy="483" r="0.9" />
            <circle cx="762" cy="485" r="1.9" />
            <circle cx="778" cy="481" r="1.1" />
            <circle cx="798" cy="476" r="1.7" />
            <circle cx="812" cy="479" r="1.0" />
            <circle cx="822" cy="491" r="1.3" />
            <circle cx="845" cy="473" r="2.2" />
            <circle cx="854" cy="476" r="1.2" />
            <circle cx="865" cy="484" r="1.5" />
            <circle cx="882" cy="467" r="1.9" />
            <circle cx="896" cy="470" r="1.1" />
            <circle cx="905" cy="482" r="1.3" />
            <circle cx="918" cy="463" r="1.6" />
            <circle cx="934" cy="467" r="1.0" />
            <circle cx="952" cy="471" r="1.8" />
            <circle cx="978" cy="486" r="1.2" />
            <circle cx="995" cy="466" r="2.0" />
            <circle cx="1012" cy="469" r="1.1" />
            <circle cx="1035" cy="474" r="1.6" />
            <circle cx="1068" cy="482" r="1.4" />
        </g>
    </g>"""
    body.append(earth_limb_elements)

    # Multi-layered Atmospheric Limb Rayleigh Scattering
    body.append('<path d="M-80,555 C260,390 900,390 1240,555" fill="none" stroke="#1e40af" stroke-width="14" opacity="0.35" />')
    body.append(f'<path d="M-80,555 C260,390 900,390 1240,555" fill="none" stroke="url(#{pfx}atmo-rim)" stroke-width="5.5" opacity="0.85" />')
    body.append('<path d="M-80,555 C260,390 900,390 1240,555" fill="none" stroke="#f0f9ff" stroke-width="1.6" opacity="0.92" />')

    # 4. Docking Approach Flight Corridor (Smooth orbital overflight clearing the station)
    dock_path_id = "sr-docking-path" if lang == "en" else "sr-hu-docking-path"
    body.append(f'<path id="{dock_path_id}" d="M-40,108 C320,62 840,62 1200,108" fill="none" stroke="#f5c46e" stroke-width="1.6" stroke-dasharray="6 8" opacity="0.65" class="dash" />')

    # Approaching Autonomous Crew/Cargo Spacecraft
    craft = f"""<!-- Approaching Autonomous Spacecraft -->
    <g>
        <!-- RCS Approach Thruster Plume Wisps -->
        <polygon points="15,-2 25,-5 23,-1" fill="#7dd3fc" opacity="0.55" />
        <polygon points="15,2 25,5 23,1" fill="#7dd3fc" opacity="0.55" />
        <!-- Solar Wings -->
        <line x1="-6" y1="-13" x2="-6" y2="13" stroke="#94a3b8" stroke-width="1.2" />
        <rect x="-11" y="-15" width="10" height="7" rx="0.8" fill="url(#{pfx}solar-panel)" stroke="#dfa438" stroke-width="0.6" />
        <rect x="-11" y="8" width="10" height="7" rx="0.8" fill="url(#{pfx}solar-panel)" stroke="#dfa438" stroke-width="0.6" />
        <!-- Service Module & Thruster Bell -->
        <polygon points="-14,-3.5 -19,-6 -17,0 -19,6 -14,3.5" fill="#475569" stroke="#1e293b" stroke-width="0.6" />
        <rect x="-14" y="-5.5" width="11" height="11" rx="1" fill="url(#{pfx}hull-v)" stroke="#1e3a5f" stroke-width="0.9" />
        <rect x="-12" y="-5" width="4" height="10" fill="url(#{pfx}mli-gold)" opacity="0.85" />
        <!-- Conical Pressurized Crew Capsule -->
        <path d="M-3,-5.5 L8,-3.5 L14,-1.8 L14,1.8 L8,3.5 L-3,5.5 Z" fill="url(#{pfx}hull-v)" stroke="#0f2942" stroke-width="0.9" />
        <!-- heatshield seam & docking ring -->
        <line x1="-3" y1="-5.5" x2="-3" y2="5.5" stroke="#0f2942" stroke-width="1" />
        <rect x="13.5" y="-1.8" width="2" height="3.6" fill="#e2e8f0" stroke="#475569" stroke-width="0.5" />
        <!-- Viewport & Navigation Strobes -->
        <ellipse cx="4" cy="-1.2" rx="2.2" ry="1.2" fill="#38bdf8" stroke="#0f2942" stroke-width="0.5" />
        <circle cx="-1" cy="-5.8" r="1.1" fill="#2ecc71" />
        <circle cx="-1" cy="5.8" r="1.1" fill="#ef4444" />
        <animateMotion dur="20s" repeatCount="indefinite" rotate="auto">
            <mpath href="#{dock_path_id}" />
        </animateMotion>
    </g>"""
    body.append(craft)

    # ==========================================================================
    # 5. WNSS STATION COMPLEX STRUCTURE
    # ==========================================================================

    # 5A. Aft Deep-Space Radiators & Truss Spine
    body.append(f"""<!-- Port & Starboard Aft Accordion Thermal Control Radiators -->
    <g id="{pfx}thermal-radiators">
        <!-- Port Top Radiator Wing (x=312..374, y=148..222) -->
        <g transform="translate(312, 148)">
            <rect x="0" y="0" width="65" height="70" rx="1.5" fill="url(#{pfx}radiator-fin)" stroke="#5c7a85" stroke-width="1.0" />
            <rect x="0" y="0" width="65" height="70" rx="1.5" fill="url(#{pfx}rad-grid)" />
            <line x1="13" y1="0" x2="13" y2="70" stroke="#47626b" stroke-width="0.9" />
            <line x1="26" y1="0" x2="26" y2="70" stroke="#47626b" stroke-width="0.9" />
            <line x1="39" y1="0" x2="39" y2="70" stroke="#47626b" stroke-width="0.9" />
            <line x1="52" y1="0" x2="52" y2="70" stroke="#47626b" stroke-width="0.9" />
            <!-- Shadow fold accents -->
            <rect x="13" y="1" width="3" height="68" fill="#526e78" opacity="0.28" />
            <rect x="39" y="1" width="3" height="68" fill="#526e78" opacity="0.28" />
            <!-- Deployment scissor boom & torque box -->
            <rect x="22" y="70" width="21" height="5" rx="1" fill="#3b535c" stroke="#94b2bd" stroke-width="0.8" />
            <line x1="28" y1="75" x2="37" y2="80" stroke="#a3c2cc" stroke-width="1.5" />
            <line x1="37" y1="75" x2="28" y2="80" stroke="#a3c2cc" stroke-width="1.5" />
        </g>
        <!-- Port Nadir Secondary Radiator Panel (x=270..312, y=242..294) -->
        <g transform="translate(272, 244)">
            <rect x="0" y="-6" width="39" height="4" rx="1" fill="#3b535c" stroke="#94b2bd" stroke-width="0.7" />
            <rect x="0" y="0" width="39" height="48" rx="1.5" fill="url(#{pfx}radiator-fin)" stroke="#5c7a85" stroke-width="0.9" />
            <rect x="0" y="0" width="39" height="48" rx="1.5" fill="url(#{pfx}rad-grid)" />
            <line x1="13" y1="0" x2="13" y2="48" stroke="#47626b" stroke-width="0.8" />
            <line x1="26" y1="0" x2="26" y2="48" stroke="#47626b" stroke-width="0.8" />
        </g>
        <!-- Starboard Nadir Primary Radiator Wing (x=765..830, y=246..316) -->
        <g transform="translate(765, 246)">
            <rect x="22" y="-7" width="21" height="5" rx="1" fill="#3b535c" stroke="#94b2bd" stroke-width="0.8" />
            <line x1="28" y1="-2" x2="37" y2="-7" stroke="#a3c2cc" stroke-width="1.5" />
            <line x1="37" y1="-2" x2="28" y2="-7" stroke="#a3c2cc" stroke-width="1.5" />
            <rect x="0" y="0" width="65" height="70" rx="1.5" fill="url(#{pfx}radiator-fin)" stroke="#5c7a85" stroke-width="1.0" />
            <rect x="0" y="0" width="65" height="70" rx="1.5" fill="url(#{pfx}rad-grid)" />
            <line x1="13" y1="0" x2="13" y2="70" stroke="#47626b" stroke-width="0.9" />
            <line x1="26" y1="0" x2="26" y2="70" stroke="#47626b" stroke-width="0.9" />
            <line x1="39" y1="0" x2="39" y2="70" stroke="#47626b" stroke-width="0.9" />
            <line x1="52" y1="0" x2="52" y2="70" stroke="#47626b" stroke-width="0.9" />
            <rect x="13" y="1" width="3" height="68" fill="#526e78" opacity="0.28" />
            <rect x="39" y="1" width="3" height="68" fill="#526e78" opacity="0.28" />
        </g>
        <!-- Starboard Zenith Secondary Radiator Panel (x=845..884, y=170..218) -->
        <g transform="translate(845, 172)">
            <rect x="0" y="0" width="39" height="48" rx="1.5" fill="url(#{pfx}radiator-fin)" stroke="#5c7a85" stroke-width="0.9" />
            <rect x="0" y="0" width="39" height="48" rx="1.5" fill="url(#{pfx}rad-grid)" />
            <line x1="13" y1="0" x2="13" y2="48" stroke="#47626b" stroke-width="0.8" />
            <line x1="26" y1="0" x2="26" y2="48" stroke="#47626b" stroke-width="0.8" />
            <rect x="0" y="50" width="39" height="4" rx="1" fill="#3b535c" stroke="#94b2bd" stroke-width="0.7" />
        </g>
    </g>""")

    # 5B. Integrated Truss System (ITS) with 3D Depth Lattice & Utility Trays
    body.append('<!-- Integrated Truss System (ITS) 3D Lattice Backbone -->')
    truss_back = []
    truss_front = []
    truss_posts = []
    for tx in range(244, 912, 16):
        truss_back.append(f"M{tx},225 L{tx + 16},239")
        truss_front.append(f"M{tx},239 L{tx + 16},225")
        truss_posts.append(f"M{tx},225 L{tx},239")
    truss_posts.append("M916,225 L916,239")

    its_svg = f"""    <g id="{pfx}integrated-truss">
        <!-- Truss Interior Shadow Volume -->
        <rect x="244" y="225" width="672" height="14" fill="#101d24" opacity="0.82" />
        <!-- Back Chord & Diagonal Webbing -->
        <line x1="244" y1="227" x2="916" y2="227" stroke="#3b5763" stroke-width="1.2" />
        <path d="{' '.join(truss_back)}" stroke="#354f59" stroke-width="1.0" fill="none" />
        <!-- Central Utility Conduit & CETA Rail Track -->
        <line x1="244" y1="232" x2="916" y2="232" stroke="#6ba4d9" stroke-width="1.8" opacity="0.6" />
        <line x1="244" y1="232" x2="916" y2="232" stroke="#e2f1f5" stroke-width="1.0" stroke-dasharray="10 6" opacity="0.9" />
        <!-- Vertical Bulkhead Struts & Front Diagonal Webbing -->
        <path d="{' '.join(truss_posts)}" stroke="#7899a6" stroke-width="1.1" fill="none" />
        <path d="{' '.join(truss_front)}" stroke="#9cbcc7" stroke-width="1.2" fill="none" />
        <!-- Upper Sunlit Longerons & Lower Shadowed Longerons -->
        <line x1="244" y1="225" x2="916" y2="225" stroke="#e6f2f5" stroke-width="1.8" />
        <line x1="244" y1="239" x2="916" y2="239" stroke="#476673" stroke-width="1.8" />
        <!-- Mobile Transporter / Rail Cart & Truss Equipment Pallets (ELCs) -->
        <rect x="292" y="222" width="24" height="6" rx="1" fill="url(#{pfx}hull-v)" stroke="#1e3a5f" stroke-width="0.8" />
        <rect x="296" y="223.5" width="7" height="3" fill="url(#{pfx}mli-gold)" />
        <rect x="838" y="236" width="26" height="6" rx="1" fill="url(#{pfx}hull-v)" stroke="#1e3a5f" stroke-width="0.8" />
        <rect x="842" y="237.5" width="8" height="3" fill="#38bdf8" />
    </g>"""
    body.append(its_svg)

    # 5C. Central Rotating Artificial-Gravity Centrifuge Torus Ring (Behind Central Node, around ITS)
    ring_svg = f"""<!-- Central Artificial-Gravity Rotating Torus Ring -->
    <g transform="translate(580, 232)">
        <g>
            <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="-360 0 0" dur="36s" repeatCount="indefinite" />
            <!-- 4 Radial Structural Transfer Spokes withribbed joint collars -->
            <g stroke="#263b42" stroke-width="0.8">
                <rect x="-4" y="-86" width="8" height="172" fill="url(#{pfx}hull-h)" />
                <rect x="-86" y="-4" width="172" height="8" fill="url(#{pfx}hull-v)" />
                <!-- Diagonal Tension Bracing Cables -->
                <line x1="-58" y1="-58" x2="58" y2="58" stroke="#7899a6" stroke-width="1.6" />
                <line x1="-58" y1="58" x2="58" y2="-58" stroke="#7899a6" stroke-width="1.6" />
                <circle cx="-41" cy="-41" r="2.2" fill="#cbd5e1" />
                <circle cx="41" cy="-41" r="2.2" fill="#cbd5e1" />
                <circle cx="-41" cy="41" r="2.2" fill="#cbd5e1" />
                <circle cx="41" cy="41" r="2.2" fill="#cbd5e1" />
                <!-- Spoke Expansion Bellows Rings -->
                <rect x="-5" y="-58" width="10" height="4" rx="1" fill="#647f8a" />
                <rect x="-5" y="-42" width="10" height="3" rx="0.8" fill="url(#{pfx}mli-gold)" />
                <rect x="-5" y="54" width="10" height="4" rx="1" fill="#647f8a" />
                <rect x="-5" y="39" width="10" height="3" rx="0.8" fill="url(#{pfx}mli-gold)" />
                <rect x="-58" y="-5" width="4" height="10" rx="1" fill="#647f8a" />
                <rect x="-42" y="-5" width="3" height="10" rx="0.8" fill="url(#{pfx}mli-gold)" />
                <rect x="54" y="-5" width="4" height="10" rx="1" fill="#647f8a" />
                <rect x="39" y="-5" width="3" height="10" rx="0.8" fill="url(#{pfx}mli-gold)" />
            </g>
            <!-- Outer Torus Ring Drop Shadow / Base Rim -->
            <circle cx="0" cy="0" r="92" fill="none" stroke="#10252b" stroke-width="21" opacity="0.65" />
            <!-- Main Pressurized Torus Hull Tube (Layered strokes for 3D cylindrical volume) -->
            <circle cx="0" cy="0" r="92" fill="none" stroke="#536f7a" stroke-width="18" />
            <circle cx="0" cy="0" r="92" fill="none" stroke="#b8ced4" stroke-width="14" />
            <circle cx="0" cy="0" r="92" fill="none" stroke="#eef6f8" stroke-width="8" />
            <circle cx="0" cy="0" r="92" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.9" />
            <!-- Outer & Inner Pressure Rim Reinforcement Rings -->
            <circle cx="0" cy="0" r="101" fill="none" stroke="#2c444e" stroke-width="1.4" />
            <circle cx="0" cy="0" r="100" fill="none" stroke="#dfa438" stroke-width="1.1" opacity="0.85" />
            <circle cx="0" cy="0" r="83" fill="none" stroke="#2c444e" stroke-width="1.4" />
            <circle cx="0" cy="0" r="84" fill="none" stroke="#6ba4d9" stroke-width="1.1" opacity="0.85" />
            <!-- Segmented Hull Bulkhead Rib Seams (24 modular segments around torus) -->
            <circle cx="0" cy="0" r="92" fill="none" stroke="#243b45" stroke-width="17.5" stroke-dasharray="2.2 21.88" opacity="0.75" />
            <circle cx="0" cy="0" r="92" fill="none" stroke="#dfa438" stroke-width="16" stroke-dasharray="1.2 46.97" stroke-dashoffset="12" opacity="0.65" />
            <!-- Illuminated Observation Viewport Windows along Centrifuge Bays -->
            <circle cx="0" cy="0" r="92" fill="none" stroke="#0c2536" stroke-width="5.2" stroke-dasharray="5 7.04" opacity="0.85" />
            <circle cx="0" cy="0" r="92" fill="none" stroke="#7dd3fc" stroke-width="3.4" stroke-dasharray="4 8.04" stroke-dashoffset="-0.5" opacity="0.92" />
            <!-- 4 Cardinal Centrifuge Transfer Nodes (at 0, 90, 180, 270 deg) -->
            <g stroke="#163247" stroke-width="1.1">
                <rect x="-8" y="-101" width="16" height="18" rx="2.5" fill="url(#{pfx}hull-h)" />
                <rect x="-5" y="-96" width="10" height="3" rx="1" fill="url(#{pfx}mli-gold)" />
                <circle cx="0" cy="-90" r="2.2" fill="#2ecc71" />
                <rect x="-8" y="83" width="16" height="18" rx="2.5" fill="url(#{pfx}hull-h)" />
                <rect x="-5" y="93" width="10" height="3" rx="1" fill="url(#{pfx}mli-gold)" />
                <circle cx="0" cy="90" r="2.2" fill="#2ecc71" />
                <rect x="-101" y="-8" width="18" height="16" rx="2.5" fill="url(#{pfx}hull-v)" />
                <rect x="-96" y="-5" width="3" height="10" rx="1" fill="url(#{pfx}mli-gold)" />
                <circle cx="-90" cy="0" r="2.2" fill="#38bdf8" />
                <rect x="83" y="-8" width="18" height="16" rx="2.5" fill="url(#{pfx}hull-v)" />
                <rect x="93" y="-5" width="3" height="10" rx="1" fill="url(#{pfx}mli-gold)" />
                <circle cx="90" cy="0" r="2.2" fill="#38bdf8" />
            </g>
        </g>
        <!-- Non-Rotating Central Hub Axis Node & Axial Docking Port -->
        <circle cx="0" cy="0" r="28" fill="#182a33" stroke="#476673" stroke-width="1.5" />
        <circle cx="0" cy="0" r="25" fill="url(#{pfx}hull-v)" stroke="#163247" stroke-width="1.5" />
        <!-- Radial Whipple Shield Panel Seams on Hub -->
        <line x1="-17" y1="-17" x2="17" y2="17" stroke="#5c7a85" stroke-width="0.9" />
        <line x1="-17" y1="17" x2="17" y2="-17" stroke="#5c7a85" stroke-width="0.9" />
        <circle cx="0" cy="0" r="18" fill="none" stroke="#3b5763" stroke-width="1.0" stroke-dasharray="4 3" />
        <!-- Gold MLI Thermal Collar around Axial Docking Mechanism -->
        <circle cx="0" cy="0" r="13.5" fill="url(#{pfx}mli-gold)" stroke="#5c3a06" stroke-width="1.0" />
        <circle cx="0" cy="0" r="10.5" fill="#0d1b24" stroke="#94b2bd" stroke-width="1.4" />
        <!-- Androgynous Docking Capture Petals & Alignment Crosshair -->
        <circle cx="0" cy="0" r="7.5" fill="none" stroke="#6ba4d9" stroke-width="1.2" stroke-dasharray="3.5 2.4" />
        <circle cx="0" cy="0" r="4" fill="#38bdf8" opacity="0.9" />
        <circle cx="0" cy="0" r="1.5" fill="#ffffff" />
    </g>"""
    body.append(ring_svg)

    # 5D. Solar Array Wings (Double Folding Blankets with Central Truss Mast, Cell Matrix & Gimbal Assembly)
    def solar_wing(x, y, w, h, is_top=True):
        half_w = (w - 8) / 2  # Two blankets of width 40 separated by 8px central mast gap (for w=88)
        r_x = half_w + 8
        mast_x = w / 2
        items = []

        # Central Folding Mast Lattice behind/between blankets
        mast_zig = []
        for my in range(0, int(h) - 8, 10):
            mast_zig.append(f"M{n(mast_x - 2.5)},{my} L{n(mast_x + 2.5)},{my + 5} L{n(mast_x - 2.5)},{my + 10}")
        items.append(f'<rect x="{n(mast_x - 3)}" y="0" width="6" height="{h}" fill="#0c1922" opacity="0.75" />')
        items.append(f'<path d="{" ".join(mast_zig)}" stroke="#7899a6" stroke-width="0.8" fill="none" />')
        items.append(f'<line x1="{n(mast_x - 2.5)}" y1="0" x2="{n(mast_x - 2.5)}" y2="{h}" stroke="#cbd5e1" stroke-width="1.1" />')
        items.append(f'<line x1="{n(mast_x + 2.5)}" y1="0" x2="{n(mast_x + 2.5)}" y2="{h}" stroke="#647f8a" stroke-width="1.1" />')

        # Left and Right Photovoltaic Blankets
        for bx in (0, r_x):
            items.append(f'<rect x="{n(bx)}" y="0" width="{n(half_w)}" height="{h}" rx="1" fill="url(#{pfx}solar-panel)" stroke="#b88628" stroke-width="1.1" />')
            items.append(f'<rect x="{n(bx)}" y="0" width="{n(half_w)}" height="{h}" rx="1" fill="url(#{pfx}pv-cells)" />')
            items.append(f'<rect x="{n(bx)}" y="0" width="{n(half_w)}" height="{h}" rx="1" fill="url(#{pfx}solar-sheen)" />')
            # Vertical silver copper busbars
            items.append(f'<line x1="{n(bx + half_w * 0.33)}" y1="0" x2="{n(bx + half_w * 0.33)}" y2="{h}" stroke="#f5c46e" stroke-width="0.6" opacity="0.7" />')
            items.append(f'<line x1="{n(bx + half_w * 0.67)}" y1="0" x2="{n(bx + half_w * 0.67)}" y2="{h}" stroke="#f5c46e" stroke-width="0.6" opacity="0.7" />')
            # Horizontal Accordion Fold Seams
            for gy in range(14, int(h), 14):
                items.append(f'<line x1="{n(bx)}" y1="{gy}" x2="{n(bx + half_w)}" y2="{gy}" stroke="#060f20" stroke-width="0.9" opacity="0.75" />')
                items.append(f'<line x1="{n(bx)}" y1="{gy + 0.8}" x2="{n(bx + half_w)}" y2="{gy + 0.8}" stroke="#ffe08a" stroke-width="0.5" opacity="0.65" />')

        # End Spreader Bar & Tension Spring Guides
        tip_y = 0 if is_top else h - 3
        items.append(f'<rect x="-2" y="{tip_y}" width="{w + 4}" height="3" rx="1" fill="url(#{pfx}hull-v)" stroke="#3b535c" stroke-width="0.8" />')
        return g(items, transform=f"translate({x}, {y})", class_="pulse-glow")

    prefix = "sr-" if lang == "en" else "sr-hu-"
    port_assembly_id = f"{prefix}port-solar-assembly"
    starboard_assembly_id = f"{prefix}starboard-solar-assembly"

    sw_port_top = "\n".join("    " + line for line in solar_wing(92, 114, 88, 102, is_top=True).splitlines())
    sw_port_bot = "\n".join("    " + line for line in solar_wing(92, 248, 88, 102, is_top=False).splitlines())
    sw_stbd_top = "\n".join("    " + line for line in solar_wing(980, 114, 88, 102, is_top=True).splitlines())
    sw_stbd_bot = "\n".join("    " + line for line in solar_wing(980, 248, 88, 102, is_top=False).splitlines())

    body.append(f"""<!-- Port Solar Array Wings (Left) -->
<g id="{port_assembly_id}">
    <!-- Port Outrigger Extension Truss Boom (x=136..234) -->
    <rect x="136" y="226" width="98" height="12" fill="#101d24" opacity="0.85" />
    <path d="M136,226 L150,238 M150,226 L136,238 M150,226 L164,238 M164,226 L150,238 M164,226 L178,238 M178,226 L164,238 M178,226 L192,238 M192,226 L178,238 M192,226 L206,238 M206,226 L192,238 M206,226 L220,238 M220,226 L206,238 M220,226 L234,238 M234,226 L220,238" stroke="#6c8d99" stroke-width="1.0" fill="none" />
    <line x1="136" y1="226" x2="234" y2="226" stroke="#e2f1f5" stroke-width="1.6" />
    <line x1="136" y1="238" x2="234" y2="238" stroke="#476673" stroke-width="1.6" />
    <line x1="136" y1="232" x2="234" y2="232" stroke="#f5c46e" stroke-width="1.2" stroke-dasharray="5 4" opacity="0.85" />
    <!-- Structural Outrigger Tension Cables -->
    <line x1="228" y1="225" x2="144" y2="219" stroke="#8faeb6" stroke-width="1.2" />
    <line x1="228" y1="239" x2="144" y2="245" stroke="#8faeb6" stroke-width="1.2" />
    <!-- Solar Blanket Deployment Canisters (Upper & Lower) -->
    <rect x="90" y="216" width="92" height="5.5" rx="1.5" fill="url(#{pfx}hull-v)" stroke="#2c444e" stroke-width="0.9" />
    <rect x="90" y="242.5" width="92" height="5.5" rx="1.5" fill="url(#{pfx}hull-v)" stroke="#2c444e" stroke-width="0.9" />
    <rect x="126" y="217" width="20" height="3.5" fill="url(#{pfx}mli-gold)" />
    <rect x="126" y="243.5" width="20" height="3.5" fill="url(#{pfx}mli-gold)" />
    <!-- Beta Gimbal Assembly (BGA) & Electronics Drive Unit -->
    <rect x="125" y="222" width="22" height="20" rx="2.5" fill="url(#{pfx}hull-v)" stroke="#163247" stroke-width="1.1" />
    <rect x="128" y="225" width="16" height="14" rx="1.5" fill="#182b36" stroke="#6ba4d9" stroke-width="0.8" />
    <circle cx="136" cy="232" r="4.5" fill="url(#{pfx}mli-gold)" stroke="#0f2942" stroke-width="0.8" />
    <circle cx="136" cy="232" r="1.8" fill="#38bdf8" />
    <!-- Solar Array Wings (Photovoltaic Blankets) -->
{sw_port_top}
{sw_port_bot}
    <!-- Solar Alpha Rotary Joint (SARJ) Race Ring Assembly (x=228..248) -->
    <rect x="228" y="223" width="20" height="18" rx="2" fill="url(#{pfx}hull-v)" stroke="#163247" stroke-width="1.1" />
    <rect x="235" y="221" width="6" height="22" rx="1" fill="url(#{pfx}mli-gold)" stroke="#5c3a06" stroke-width="0.9" />
    <line x1="231" y1="224" x2="231" y2="240" stroke="#476673" stroke-width="1.0" />
    <line x1="245" y1="224" x2="245" y2="240" stroke="#476673" stroke-width="1.0" />
    <circle cx="238" cy="232" r="2.2" fill="#38bdf8" />
</g>""")

    body.append(f"""<!-- Starboard Solar Array Wings (Right) -->
<g id="{starboard_assembly_id}">
    <!-- Starboard Outrigger Extension Truss Boom (x=926..1024) -->
    <rect x="926" y="226" width="98" height="12" fill="#101d24" opacity="0.85" />
    <path d="M926,226 L940,238 M940,226 L926,238 M940,226 L954,238 M954,226 L940,238 M954,226 L968,238 M968,226 L954,238 M968,226 L982,238 M982,226 L968,238 M982,226 L996,238 M996,226 L982,238 M996,226 L1010,238 M1010,226 L996,238 M1010,226 L1024,238 M1024,226 L1010,238" stroke="#6c8d99" stroke-width="1.0" fill="none" />
    <line x1="926" y1="226" x2="1024" y2="226" stroke="#e2f1f5" stroke-width="1.6" />
    <line x1="926" y1="238" x2="1024" y2="238" stroke="#476673" stroke-width="1.6" />
    <line x1="926" y1="232" x2="1024" y2="232" stroke="#f5c46e" stroke-width="1.2" stroke-dasharray="5 4" opacity="0.85" />
    <!-- Structural Outrigger Tension Cables -->
    <line x1="932" y1="225" x2="1016" y2="219" stroke="#8faeb6" stroke-width="1.2" />
    <line x1="932" y1="239" x2="1016" y2="245" stroke="#8faeb6" stroke-width="1.2" />
    <!-- Solar Blanket Deployment Canisters (Upper & Lower) -->
    <rect x="978" y="216" width="92" height="5.5" rx="1.5" fill="url(#{pfx}hull-v)" stroke="#2c444e" stroke-width="0.9" />
    <rect x="978" y="242.5" width="92" height="5.5" rx="1.5" fill="url(#{pfx}hull-v)" stroke="#2c444e" stroke-width="0.9" />
    <rect x="1014" y="217" width="20" height="3.5" fill="url(#{pfx}mli-gold)" />
    <rect x="1014" y="243.5" width="20" height="3.5" fill="url(#{pfx}mli-gold)" />
    <!-- Beta Gimbal Assembly (BGA) & Electronics Drive Unit -->
    <rect x="1013" y="222" width="22" height="20" rx="2.5" fill="url(#{pfx}hull-v)" stroke="#163247" stroke-width="1.1" />
    <rect x="1016" y="225" width="16" height="14" rx="1.5" fill="#182b36" stroke="#6ba4d9" stroke-width="0.8" />
    <circle cx="1024" cy="232" r="4.5" fill="url(#{pfx}mli-gold)" stroke="#0f2942" stroke-width="0.8" />
    <circle cx="1024" cy="232" r="1.8" fill="#38bdf8" />
    <!-- Solar Array Wings (Photovoltaic Blankets) -->
{sw_stbd_top}
{sw_stbd_bot}
    <!-- Solar Alpha Rotary Joint (SARJ) Race Ring Assembly (x=912..932) -->
    <rect x="912" y="223" width="20" height="18" rx="2" fill="url(#{pfx}hull-v)" stroke="#163247" stroke-width="1.1" />
    <rect x="919" y="221" width="6" height="22" rx="1" fill="url(#{pfx}mli-gold)" stroke="#5c3a06" stroke-width="0.9" />
    <line x1="915" y1="224" x2="915" y2="240" stroke="#476673" stroke-width="1.0" />
    <line x1="929" y1="224" x2="929" y2="240" stroke="#476673" stroke-width="1.0" />
    <circle cx="922" cy="232" r="2.2" fill="#38bdf8" />
</g>""")

    # 5E. Port Pressurized Science & Habitation Complex (x=405..535, y=214..250)
    body.append(f"""<!-- Primary Port Science and Habitation Module Complex -->
    <g transform="translate(405, 214)">
        <!-- Conical PMA/CBM Transfer Adapter to Central Node (x=114..136) -->
        <polygon points="114,4 134,9 134,27 114,32" fill="url(#{pfx}hull-dark)" stroke="#163247" stroke-width="1.1" />
        <rect x="122" y="7" width="4" height="22" fill="url(#{pfx}mli-gold)" opacity="0.9" />
        <!-- Main Cylindrical Pressure Hull with Conical End Bulkheads (x=8..114, y=0..36) -->
        <polygon points="0,6 8,0 8,36 0,30" fill="url(#{pfx}hull-v)" stroke="#163247" stroke-width="1.1" />
        <rect x="8" y="0" width="106" height="36" rx="2" fill="url(#{pfx}hull-v)" stroke="#163247" stroke-width="1.3" />
        <!-- Micrometeoroid Whipple Shield Waffle Seams & Girth Rings -->
        <rect x="28" y="-1" width="4" height="38" rx="1" fill="#8aa6b0" stroke="#163247" stroke-width="0.8" />
        <rect x="58" y="-1" width="4" height="38" rx="1" fill="#8aa6b0" stroke="#163247" stroke-width="0.8" />
        <rect x="88" y="-1" width="4" height="38" rx="1" fill="#8aa6b0" stroke="#163247" stroke-width="0.8" />
        <line x1="8" y1="9" x2="114" y2="9" stroke="#6c8994" stroke-width="0.7" />
        <line x1="8" y1="27" x2="114" y2="27" stroke="#435d66" stroke-width="0.8" />
        <line x1="18" y1="9" x2="18" y2="27" stroke="#7f9ca6" stroke-width="0.6" />
        <line x1="45" y1="9" x2="45" y2="27" stroke="#7f9ca6" stroke-width="0.6" />
        <line x1="75" y1="9" x2="75" y2="27" stroke="#7f9ca6" stroke-width="0.6" />
        <line x1="101" y1="9" x2="101" y2="27" stroke="#7f9ca6" stroke-width="0.6" />
        <!-- Gold Kapton MLI Blankets & EVA Handrail Tracks -->
        <rect x="11" y="2" width="15" height="5" rx="0.8" fill="url(#{pfx}mli-gold)" opacity="0.85" />
        <rect x="94" y="2" width="16" height="5" rx="0.8" fill="url(#{pfx}mli-gold)" opacity="0.85" />
        <line x1="12" y1="12" x2="110" y2="12" stroke="#f5c46e" stroke-width="1.2" stroke-dasharray="8 4" />
        <line x1="12" y1="24" x2="110" y2="24" stroke="#d99b26" stroke-width="1.0" stroke-dasharray="8 4" />
        <!-- Zenith Research Airlock & Thermal Radiator Shroud (x=66..84, y=-14..0) -->
        <rect x="66" y="-12" width="18" height="12" rx="1.5" fill="url(#{pfx}hull-h)" stroke="#163247" stroke-width="1.0" />
        <rect x="64" y="-15" width="22" height="3.5" rx="1" fill="url(#{pfx}mli-gold)" stroke="#5c3a06" stroke-width="0.8" />
        <circle cx="75" cy="-6" r="2.5" fill="#38bdf8" stroke="#163247" stroke-width="0.7" />
        <!-- Nadir 360-Degree Faceted Sapphire Glass Observation Cupola (x=33..63, y=36..52) -->
        <polygon points="33,36 37,43 59,43 63,36" fill="url(#{pfx}hull-dark)" stroke="#163247" stroke-width="1.0" />
        <polygon points="37,43 42,51 54,51 59,43" fill="#0f2942" stroke="#163247" stroke-width="1.1" />
        <!-- Illuminated Cupola Window Panes -->
        <polygon points="38.5,43.5 44.5,43.5 45.5,49.5 42.5,49.5" fill="#38bdf8" opacity="0.9" />
        <rect x="46.2" y="43.5" width="3.6" height="6" fill="#bae6fd" />
        <polygon points="51.5,43.5 57.5,43.5 53.5,49.5 50.5,49.5" fill="#0284c7" opacity="0.9" />
        <!-- Pressurized Lab Viewports -->
        <circle cx="43" cy="18" r="3.4" fill="#0f2942" stroke="#435d66" stroke-width="0.9" />
        <circle cx="43" cy="18" r="2.2" fill="#7dd3fc" />
        <circle cx="42.3" cy="17.3" r="0.7" fill="#ffffff" />
        <circle cx="75" cy="18" r="3.4" fill="#0f2942" stroke="#435d66" stroke-width="0.9" />
        <circle cx="75" cy="18" r="2.2" fill="#7dd3fc" />
        <circle cx="74.3" cy="17.3" r="0.7" fill="#ffffff" />
    </g>""")

    # 5F. Starboard Habitation, Cryogenic Propulsion & Exposed Payload Complex (x=625..785, y=214..250)
    body.append(f"""<!-- Starboard Habitation, Logistics and Exposed Payload Complex -->
    <g transform="translate(625, 214)">
        <!-- Conical PMA/CBM Transfer Adapter from Central Node (x=0..20) -->
        <polygon points="0,9 20,4 20,32 0,27" fill="url(#{pfx}hull-dark)" stroke="#163247" stroke-width="1.1" />
        <rect x="12" y="7" width="4" height="22" fill="url(#{pfx}mli-gold)" opacity="0.9" />
        <!-- Main Cylindrical Habitation & Centrifuge Engineering Module (x=20..126, y=0..36) -->
        <rect x="20" y="0" width="106" height="36" rx="2" fill="url(#{pfx}hull-v)" stroke="#163247" stroke-width="1.3" />
        <polygon points="126,0 134,6 134,30 126,36" fill="url(#{pfx}hull-v)" stroke="#163247" stroke-width="1.1" />
        <!-- Structural Girth Rings & Micrometeoroid Shield Panels -->
        <rect x="46" y="-1" width="4" height="38" rx="1" fill="#8aa6b0" stroke="#163247" stroke-width="0.8" />
        <rect x="74" y="-1" width="4" height="38" rx="1" fill="#8aa6b0" stroke="#163247" stroke-width="0.8" />
        <rect x="102" y="-1" width="4" height="38" rx="1" fill="#8aa6b0" stroke="#163247" stroke-width="0.8" />
        <line x1="20" y1="9" x2="126" y2="9" stroke="#6c8994" stroke-width="0.7" />
        <line x1="20" y1="27" x2="126" y2="27" stroke="#435d66" stroke-width="0.8" />
        <line x1="33" y1="9" x2="33" y2="27" stroke="#7f9ca6" stroke-width="0.6" />
        <line x1="61" y1="9" x2="61" y2="27" stroke="#7f9ca6" stroke-width="0.6" />
        <line x1="89" y1="9" x2="89" y2="27" stroke="#7f9ca6" stroke-width="0.6" />
        <line x1="114" y1="9" x2="114" y2="27" stroke="#7f9ca6" stroke-width="0.6" />
        <!-- EVA Handrails & MLI Thermal Blankets -->
        <rect x="24" y="2" width="18" height="5" rx="0.8" fill="url(#{pfx}mli-gold)" opacity="0.85" />
        <line x1="24" y1="5" x2="122" y2="5" stroke="#f5c46e" stroke-width="1.1" />
        <line x1="24" y1="31" x2="122" y2="31" stroke="#c4821a" stroke-width="1.1" />
        <!-- Zenith Logistics Module / Cryogenic Propellant Depot Pod (x=54..82, y=-18..0) -->
        <rect x="54" y="-16" width="28" height="16" rx="3" fill="url(#{pfx}hull-h)" stroke="#163247" stroke-width="1.1" />
        <rect x="57" y="-12" width="22" height="4" rx="1" fill="url(#{pfx}mli-gold)" />
        <rect x="61" y="-20" width="14" height="4" rx="1" fill="#3b535c" stroke="#94b2bd" stroke-width="0.8" />
        <!-- Viewports -->
        <circle cx="61" cy="18" r="3.2" fill="#0f2942" stroke="#435d66" stroke-width="0.9" />
        <circle cx="61" cy="18" r="2.0" fill="#7dd3fc" />
        <circle cx="89" cy="18" r="3.2" fill="#0f2942" stroke="#435d66" stroke-width="0.9" />
        <circle cx="89" cy="18" r="2.0" fill="#7dd3fc" />
        <!-- Starboard Exposed Experiment Facility (JEM-EF Style) Pallet (x=134..166, y=10..28) -->
        <rect x="134" y="12" width="30" height="12" rx="1" fill="#334c57" stroke="#94b2bd" stroke-width="0.9" />
        <line x1="144" y1="12" x2="144" y2="24" stroke="#94b2bd" stroke-width="0.8" />
        <line x1="154" y1="12" x2="154" y2="24" stroke="#94b2bd" stroke-width="0.8" />
        <rect x="137" y="7" width="7" height="5" rx="0.8" fill="url(#{pfx}mli-gold)" stroke="#5c3a06" stroke-width="0.6" />
        <rect x="147" y="8" width="6" height="4" rx="0.8" fill="#38bdf8" stroke="#0f2942" stroke-width="0.6" />
        <circle cx="159" cy="10" r="2.5" fill="#e2e8f0" stroke="#334c57" stroke-width="0.7" />
        <!-- Nadir Scientific Sensor & Optical Laser Comm Pod (x=82..118, y=36..50) -->
        <rect x="82" y="36" width="34" height="12" rx="1.5" fill="#3b535c" stroke="#163247" stroke-width="1.0" />
        <rect x="85" y="38" width="8" height="8" rx="1" fill="url(#{pfx}mli-gold)" />
        <rect x="96" y="38" width="8" height="8" rx="1" fill="#38bdf8" />
        <circle cx="110" cy="42" r="3" fill="#0f172a" stroke="#94b2bd" stroke-width="0.8" />
        <circle cx="110" cy="42" r="1.2" fill="#2ecc71" />
    </g>""")

    # 5G. Articulated Dexterous Robotic Manipulator Arm (Canadarm3)
    body.append(f"""<!-- Articulated Robotic Manipulator Arm (Canadarm3) -->
    <g transform="translate(492, 214)">
        <!-- Mobile Base Servicer (MBS) Cradle -->
        <rect x="-9" y="-6" width="18" height="6" rx="1.2" fill="url(#{pfx}hull-v)" stroke="#163247" stroke-width="0.9" />
        <rect x="-5" y="-4.5" width="10" height="3" fill="url(#{pfx}mli-gold)" />
        <!-- Lower & Upper Composite Tubular Boom Segments -->
        <path d="M0,-6 L-19,-29 L-46,-18 L-70,-37" fill="none" stroke="#1e293b" stroke-width="5.0" stroke-linecap="round" stroke-linejoin="round" />
        <path d="M0,-6 L-19,-29 L-46,-18 L-70,-37" fill="none" stroke="#e2edf0" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" />
        <!-- Gold Thermal Bands & Black Carbon Striping on Boom -->
        <line x1="-7" y1="-14.5" x2="-12" y2="-20.5" stroke="#dfa438" stroke-width="3.4" />
        <line x1="-29" y1="-25" x2="-36" y2="-22" stroke="#334155" stroke-width="3.4" />
        <line x1="-55" y1="-25" x2="-61" y2="-30" stroke="#dfa438" stroke-width="3.4" />
        <!-- Motorized Roll/Pitch/Yaw Joint Housings -->
        <circle cx="0" cy="-6" r="3.6" fill="url(#{pfx}mli-gold)" stroke="#163247" stroke-width="0.9" />
        <circle cx="-19" cy="-29" r="3.5" fill="url(#{pfx}mli-gold)" stroke="#163247" stroke-width="0.9" />
        <circle cx="-19" cy="-29" r="1.3" fill="#334155" />
        <circle cx="-46" cy="-18" r="3.5" fill="url(#{pfx}mli-gold)" stroke="#163247" stroke-width="0.9" />
        <circle cx="-46" cy="-18" r="1.3" fill="#334155" />
        <!-- Latching End Effector (LEE) & Laser Vision Camera -->
        <circle cx="-70" cy="-37" r="4.0" fill="#ffffff" stroke="#c95a41" stroke-width="1.2" />
        <line x1="-73" y1="-39" x2="-79" y2="-41" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round" />
        <line x1="-72" y1="-40" x2="-76" y2="-46" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round" />
        <circle cx="-70" cy="-37" r="1.5" fill="#38bdf8" />
    </g>""")

    # 5H. Docked Vehicles (Port Crew Spaceplane & Starboard Nadir Cargo Spacecraft)
    body.append(f"""<!-- Docked Reusable Crew Lifting-Body Spaceplane (Port Axial Port) -->
    <g transform="translate(362, 232)">
        <!-- Pressurized PMA Docking Tunnel Adapter (x=31..43) -->
        <polygon points="31,-5.5 43,-7.5 43,7.5 31,5.5" fill="url(#{pfx}hull-dark)" stroke="#163247" stroke-width="1.0" />
        <rect x="35" y="-6" width="3.5" height="12" fill="url(#{pfx}mli-gold)" />
        <!-- Swept Delta Wings & Cantilevered Winglets (Top & Bottom in Plan/Side-Oblique View) -->
        <polygon points="4,-5 24,-23 30,-23 27,-4" fill="#c95a41" stroke="#5c1f12" stroke-width="0.9" />
        <polygon points="10,-7 25,-21 28,-21 25,-6" fill="#e07a5f" opacity="0.65" />
        <polygon points="4,5 24,23 30,23 27,4" fill="#9e3f2a" stroke="#5c1f12" stroke-width="0.9" />
        <rect x="24" y="-24" width="7" height="2" rx="0.8" fill="#1e293b" />
        <rect x="24" y="22" width="7" height="2" rx="0.8" fill="#1e293b" />
        <!-- Lifting-Body Fuselage with Black RCC Thermal Protection Chine -->
        <path d="M-12,0 C-12,-4 -4,-10 8,-10 L31,-5.5 L31,5.5 L8,10 C-4,10 -12,4 -12,0 Z" fill="url(#{pfx}hull-v)" stroke="#163247" stroke-width="1.2" />
        <!-- Carbon-Carbon Black TPS Belly/Chine Shielding & Nose Cap -->
        <path d="M-12,0 C-12,4 -4,10 8,10 L31,5.5 L31,1.5 L6,3.5 C-3,3.5 -8,1 -12,0 Z" fill="#1e293b" opacity="0.88" />
        <path d="M-12,0 C-12,-2.8 -8.5,-5.5 -5,-6.8 L-5,6.8 C-8.5,5.5 -12,2.8 -12,0 Z" fill="#1e293b" />
        <!-- Cockpit Wraparound Windshield & Docking Hatch Markings -->
        <path d="M-1,-5.5 C3,-6 7,-4.5 7,0 C7,4.5 3,6 -1,5.5 C1,3 1,-3 -1,-5.5 Z" fill="#38bdf8" stroke="#0f2942" stroke-width="0.7" />
        <line x1="16" y1="-7.5" x2="16" y2="3" stroke="#647f8a" stroke-width="0.7" />
        <circle cx="22" cy="-2" r="1.8" fill="#7dd3fc" stroke="#0f2942" stroke-width="0.5" />
    </g>""")

    body.append(f"""<!-- Docked Autonomous Resupply Cargo Capsule (Starboard Nadir Port) -->
    <g transform="translate(665, 250)">
        <!-- Nadir Docking Adapter Ring -->
        <rect x="-7" y="0" width="14" height="6" rx="1" fill="url(#{pfx}hull-h)" stroke="#163247" stroke-width="0.9" />
        <rect x="-5" y="1.5" width="10" height="3" fill="url(#{pfx}mli-gold)" />
        <!-- Pressurized Conical Capsule & Cylindrical Trunk -->
        <polygon points="-9,6 9,6 14,19 -14,19" fill="url(#{pfx}hull-h)" stroke="#163247" stroke-width="1.1" />
        <rect x="-14" y="19" width="28" height="14" rx="1" fill="url(#{pfx}hull-h)" stroke="#163247" stroke-width="1.1" />
        <!-- Unpressurized Trunk Radiator Fin Lines & Aft Heatshield Rim -->
        <line x1="-14" y1="19" x2="14" y2="19" stroke="#163247" stroke-width="1.1" />
        <line x1="-7" y1="19" x2="-7" y2="33" stroke="#6c8994" stroke-width="0.7" />
        <line x1="0" y1="19" x2="0" y2="33" stroke="#6c8994" stroke-width="0.7" />
        <line x1="7" y1="19" x2="7" y2="33" stroke="#6c8994" stroke-width="0.7" />
        <rect x="-12" y="33" width="24" height="2.5" rx="1" fill="#1e293b" />
        <circle cx="0" cy="12.5" r="2.2" fill="#38bdf8" stroke="#0f2942" stroke-width="0.6" />
        <!-- Deployed Cargo Capsule Solar Array Wings -->
        <line x1="-14" y1="25" x2="-40" y2="25" stroke="#94b2bd" stroke-width="1.4" />
        <line x1="14" y1="25" x2="40" y2="25" stroke="#94b2bd" stroke-width="1.4" />
        <rect x="-42" y="18" width="24" height="14" rx="1" fill="url(#{pfx}solar-panel)" stroke="#dfa438" stroke-width="0.9" />
        <rect x="-42" y="18" width="24" height="14" rx="1" fill="url(#{pfx}pv-cells)" />
        <rect x="18" y="18" width="24" height="14" rx="1" fill="url(#{pfx}solar-panel)" stroke="#dfa438" stroke-width="0.9" />
        <rect x="18" y="18" width="24" height="14" rx="1" fill="url(#{pfx}pv-cells)" />
    </g>""")

    # 5I. High-Gain Deep Space Telemetry Dish Assembly (Zenith Tower at x=580, y=105)
    body.append(f"""<!-- High-Gain Deep Space Telemetry Antenna Assembly -->
    <g transform="translate(580, 105)">
        <!-- Lattice Antenna Mast & Gimbal Base attached to Torus/Truss Spine -->
        <rect x="-3" y="12" width="6" height="20" fill="#101d24" stroke="#7899a6" stroke-width="0.9" />
        <path d="M-3,12 L3,18 L-3,24 L3,30" stroke="#9cbcc7" stroke-width="0.8" fill="none" />
        <rect x="-5" y="10" width="10" height="4" rx="1" fill="url(#{pfx}mli-gold)" stroke="#5c3a06" stroke-width="0.7" />
        <!-- Parabolic High-Gain Mesh Reflector Dish -->
        <path d="M-24,7 C-13,-9 13,-9 24,7 C12,2 -12,2 -24,7 Z" fill="#1e3a4a" opacity="0.65" />
        <path d="M-24,7 C-13,-9 13,-9 24,7" fill="none" stroke="url(#{pfx}mli-gold)" stroke-width="3.0" stroke-linecap="round" />
        <path d="M-18,4 C-9,-4 9,-4 18,4" fill="none" stroke="#94b2bd" stroke-width="0.8" opacity="0.8" />
        <!-- Tripod Sub-Reflector Struts & Feed Horn -->
        <line x1="-13" y1="2" x2="0" y2="-9" stroke="#cbd5e1" stroke-width="1.1" />
        <line x1="13" y1="2" x2="0" y2="-9" stroke="#cbd5e1" stroke-width="1.1" />
        <line x1="0" y1="4" x2="0" y2="-10" stroke="#ffffff" stroke-width="1.6" />
        <circle cx="0" cy="-10" r="2.6" fill="#f5c46e" stroke="#0f2942" stroke-width="0.7" />
        <!-- Expanding Radio Telemetry Ripples -->
        <circle cx="0" cy="-11" r="8" fill="none" stroke="#6BA4D9" stroke-width="1.8">
            <animate attributeName="r" values="6;26" dur="2.4s" repeatCount="indefinite" />
            <animate attributeName="opacity" values="0.9;0" dur="2.4s" repeatCount="indefinite" />
        </circle>
        <circle cx="0" cy="-11" r="8" fill="none" stroke="#6BA4D9" stroke-width="1.8">
            <animate attributeName="r" values="6;26" dur="2.4s" begin="1.2s" repeatCount="indefinite" />
            <animate attributeName="opacity" values="0.9;0" dur="2.4s" begin="1.2s" repeatCount="indefinite" />
        </circle>
    </g>""")

    # 6. HUD Telemetry Overlays
    hud_bar = f"""<!-- TOP HUD TELEMETRY BAR -->
    <g font-family="Manrope, sans-serif" font-size="11" font-weight="700" letter-spacing="1.5">
        <rect x="330" y="18" width="500" height="32" rx="16" fill="#04121a" stroke="#6BA4D9" stroke-width="1.2" opacity="0.95" />
        <circle cx="345" cy="34" r="3" fill="#2ecc71" />
        <text x="357" y="38" fill="#6BA4D9">{hud_alt}</text>
        <text x="520" y="38" fill="#f5c46e">{hud_vel}</text>
        <text x="680" y="38" fill="#2ecc71">{hud_crew}</text>
    </g>"""
    body.append(hud_bar)

    badges = f"""<!-- Bottom-left corner telemetry badge -->
    <g font-family="Manrope, sans-serif" font-size="10" font-weight="600" letter-spacing="1">
        <rect x="30" y="445" width="245" height="50" rx="8" fill="#04121a" stroke="rgba(107, 164, 217, 0.45)" stroke-width="1" opacity="0.95" />
        <text x="44" y="468" fill="#f5c46e">{hud_badge_l1}</text>
        <text x="44" y="484" fill="#bedbd6">{hud_badge_l2}</text>
    </g>
    <!-- Bottom-right corner telemetry badge -->
    <g font-family="Manrope, sans-serif" font-size="10" font-weight="600" letter-spacing="1" text-anchor="end">
        <rect x="885" y="445" width="245" height="50" rx="8" fill="#04121a" stroke="rgba(107, 164, 217, 0.45)" stroke-width="1" opacity="0.95" />
        <text x="1116" y="468" fill="#6BA4D9">{hud_badge_r1}</text>
        <text x="1116" y="484" fill="#bedbd6">{hud_badge_r2}</text>
    </g>"""
    body.append(badges)

    inner_content = "\n".join(body)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" class="ill" viewBox="0 0 1160 520">
{defs}
    <g clip-path="url(#{clip_id})">
{inner_content}
    </g>
</svg>"""


# ==============================================================================
# 2. EARTH-MOON-MARS INTERPLANETARY CORRIDOR SVG (1160 x 480)
# ==============================================================================
def build_lunar_mars_svg(lang="en") -> str:
    pfx = "sr-co-en-" if lang == "en" else "sr-co-hu-"
    clip_id = "sr-clip2" if lang == "en" else "sr-hu-clip2"

    if lang == "hu":
        hud_header = "HOLD-BÁZIS ÉS MARS KÖZI TRANSZFERFOLYOSÓ"
        lbl_earth_title = "FÖLD"
        lbl_earth_sub = "BÁZISÁLLOMÁS"
        lbl_moon_title = "HOLD PROGRAM"
        lbl_moon_sub = "2026-2030"
        lbl_mars_title = "MARS EXPEDÍCIÓ"
        lbl_mars_sub = "2035-2040"
        lbl_tli = "TLI Δv: 3.15 km/s"
        lbl_tmi = "HOHMANN TRANSZFER · Δv: 3.60 km/s · 210 NAP"
    else:
        hud_header = "MOON BASE AND MARS INTERPLANETARY CORRIDOR"
        lbl_earth_title = "EARTH"
        lbl_earth_sub = "PRIMARY BASE"
        lbl_moon_title = "LUNAR MISSION"
        lbl_moon_sub = "2026-2030"
        lbl_mars_title = "MARS EXPEDITION"
        lbl_mars_sub = "2035-2040"
        lbl_tli = "TLI Δv: 3.15 km/s"
        lbl_tmi = "HOHMANN TRANSFER · Δv: 3.60 km/s · 210 DAYS"

    rng = random.Random(108)

    defs = f"""    <defs>
        <clipPath id="{clip_id}">
            <rect width="1160" height="480" />
        </clipPath>
        <clipPath id="{clip_id}-earth">
            <circle cx="0" cy="0" r="65" />
        </clipPath>
        <clipPath id="{clip_id}-moon">
            <circle cx="0" cy="0" r="38" />
        </clipPath>
        <clipPath id="{clip_id}-mars">
            <circle cx="0" cy="0" r="62" />
        </clipPath>
        <style>
            @keyframes twinkle {{ 0%, 100% {{ opacity: 0.25; }} 50% {{ opacity: 1; }} }}
            @keyframes dash {{ to {{ stroke-dashoffset: -40; }} }}
            .twinkle {{ animation: twinkle 3.2s ease-in-out infinite; }}
            .twinkle:nth-of-type(2n) {{ animation-duration: 4.5s; animation-delay: 0.8s; }}
            .twinkle:nth-of-type(3n) {{ animation-duration: 2.8s; animation-delay: 1.5s; }}
            .dash {{ animation: dash 2.5s linear infinite; }}
            text {{ font-family: "Manrope", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
        </style>
        <radialGradient id="{pfx}deep-space" cx="48%" cy="38%" r="68%">
            <stop offset="0%" stop-color="#0b1f2c" />
            <stop offset="45%" stop-color="#05111a" />
            <stop offset="85%" stop-color="#02080e" />
            <stop offset="100%" stop-color="#010408" />
        </radialGradient>
        <radialGradient id="{pfx}nebula-left" cx="22%" cy="48%" r="42%">
            <stop offset="0%" stop-color="#0e4866" stop-opacity="0.24" />
            <stop offset="60%" stop-color="#082638" stop-opacity="0.08" />
            <stop offset="100%" stop-color="#010408" stop-opacity="0" />
        </radialGradient>
        <radialGradient id="{pfx}nebula-right" cx="82%" cy="52%" r="42%">
            <stop offset="0%" stop-color="#5c2414" stop-opacity="0.22" />
            <stop offset="60%" stop-color="#2e1109" stop-opacity="0.08" />
            <stop offset="100%" stop-color="#010408" stop-opacity="0" />
        </radialGradient>
        <radialGradient id="{pfx}earth-ocean-rad" cx="30%" cy="26%" r="72%">
            <stop offset="0%" stop-color="#7dd3fc" />
            <stop offset="18%" stop-color="#0284c7" />
            <stop offset="52%" stop-color="#035388" />
            <stop offset="82%" stop-color="#072a47" />
            <stop offset="100%" stop-color="#031221" />
        </radialGradient>
        <radialGradient id="{pfx}earth-atmo" cx="50%" cy="50%" r="50%">
            <stop offset="76%" stop-color="#38bdf8" stop-opacity="0" />
            <stop offset="92%" stop-color="#38bdf8" stop-opacity="0.25" />
            <stop offset="100%" stop-color="#bae6fd" stop-opacity="0.7" />
        </radialGradient>
        <radialGradient id="{pfx}moon-rad" cx="30%" cy="26%" r="72%">
            <stop offset="0%" stop-color="#ffffff" />
            <stop offset="28%" stop-color="#d8e0e8" />
            <stop offset="62%" stop-color="#94a3b8" />
            <stop offset="88%" stop-color="#475569" />
            <stop offset="100%" stop-color="#1e293b" />
        </radialGradient>
        <radialGradient id="{pfx}mars-rad" cx="30%" cy="26%" r="72%">
            <stop offset="0%" stop-color="#fdba74" />
            <stop offset="25%" stop-color="#ea580c" />
            <stop offset="58%" stop-color="#b83a0b" />
            <stop offset="85%" stop-color="#6e2009" />
            <stop offset="100%" stop-color="#2e0b02" />
        </radialGradient>
        <radialGradient id="{pfx}mars-atmo" cx="50%" cy="50%" r="50%">
            <stop offset="78%" stop-color="#fb923c" stop-opacity="0" />
            <stop offset="93%" stop-color="#fb923c" stop-opacity="0.22" />
            <stop offset="100%" stop-color="#fed7aa" stop-opacity="0.58" />
        </radialGradient>
        <linearGradient id="{pfx}earth-term" x1="25%" y1="20%" x2="88%" y2="82%">
            <stop offset="0%" stop-color="#020617" stop-opacity="0" />
            <stop offset="38%" stop-color="#031026" stop-opacity="0.08" />
            <stop offset="58%" stop-color="#041838" stop-opacity="0.55" />
            <stop offset="76%" stop-color="#020614" stop-opacity="0.88" />
            <stop offset="100%" stop-color="#01030a" stop-opacity="0.97" />
        </linearGradient>
        <linearGradient id="{pfx}moon-term" x1="22%" y1="18%" x2="86%" y2="80%">
            <stop offset="0%" stop-color="#020617" stop-opacity="0" />
            <stop offset="42%" stop-color="#020617" stop-opacity="0.1" />
            <stop offset="60%" stop-color="#090f1c" stop-opacity="0.68" />
            <stop offset="78%" stop-color="#030712" stop-opacity="0.92" />
            <stop offset="100%" stop-color="#010308" stop-opacity="0.98" />
        </linearGradient>
        <linearGradient id="{pfx}mars-term" x1="24%" y1="18%" x2="88%" y2="82%">
            <stop offset="0%" stop-color="#170502" stop-opacity="0" />
            <stop offset="40%" stop-color="#260903" stop-opacity="0.08" />
            <stop offset="60%" stop-color="#2b0b04" stop-opacity="0.58" />
            <stop offset="78%" stop-color="#0d0302" stop-opacity="0.89" />
            <stop offset="100%" stop-color="#040101" stop-opacity="0.97" />
        </linearGradient>
        <filter id="{pfx}planet-glow" x="-25%" y="-25%" width="150%" height="150%">
            <feGaussianBlur stdDeviation="4" result="blur" />
            <feComposite in="SourceGraphic" in2="blur" operator="over" />
        </filter>
    </defs>"""

    body = []
    # 1. Deep Space Field & Nebula Depth
    body.append(f'<rect width="1160" height="480" fill="url(#{pfx}deep-space)" />')
    body.append(f'<ellipse cx="240" cy="240" rx="340" ry="200" fill="url(#{pfx}nebula-left)" />')
    body.append(f'<ellipse cx="940" cy="240" rx="340" ry="200" fill="url(#{pfx}nebula-right)" />')

    # Faint Interplanetary Astrodynamics Polar & Cartesian Grid
    grid_lines = []
    for y_g in (120, 240, 360):
        grid_lines.append(f'<line x1="40" y1="{y_g}" x2="1120" y2="{y_g}" stroke="#1e405a" stroke-width="0.8" stroke-dasharray="4 8" opacity="0.35" />')
    for x_g in (180, 540, 960):
        grid_lines.append(f'<line x1="{x_g}" y1="40" x2="{x_g}" y2="440" stroke="#1e405a" stroke-width="0.8" stroke-dasharray="4 8" opacity="0.35" />')
    body.append('<g>\n' + "\n".join(grid_lines) + "\n</g>")

    # Starfield
    stars = []
    bright_stars = [
        (80, 70, 1.4, "#ffffff"), (220, 110, 1.5, "#bae6fd"), (380, 50, 1.3, "#ffffff"),
        (490, 90, 1.6, "#fde68a"), (620, 60, 1.2, "#ffffff"), (740, 120, 1.5, "#bae6fd"),
        (860, 70, 1.7, "#ffffff"), (1020, 110, 1.4, "#fed7aa"), (1110, 50, 1.6, "#ffffff"),
        (140, 410, 1.5, "#ffffff"), (320, 380, 1.3, "#bae6fd"), (680, 420, 1.6, "#ffffff"),
        (820, 390, 1.4, "#fde68a"), (1080, 420, 1.6, "#ffffff")
    ]
    for sx, sy, sr, scol in bright_stars:
        stars.append(f'<circle class="twinkle" cx="{sx}" cy="{sy}" r="{sr}" fill="{scol}" />')
    faint_stars = []
    for _ in range(95):
        fx = rng.uniform(20, 1140)
        fy = rng.uniform(20, 460)
        fr = rng.uniform(0.5, 0.95)
        faint_stars.append(f'<circle cx="{n(fx)}" cy="{n(fy)}" r="{n(fr)}" />')
    body.append('<g fill="#ffffff" opacity="0.6">\n' + "\n".join(faint_stars) + "\n</g>")
    body.append('<g>\n' + "\n".join(stars) + "\n</g>")

    # 2. Interplanetary Transfer Trajectory Paths (Smooth continuous closed cyclic loops)
    path_moon_id = "sr-path-moon" if lang == "en" else "sr-hu-path-moon"
    path_mars_id = "sr-path-mars" if lang == "en" else "sr-hu-path-mars"

    # Gravitational Well Contours & L1 / L2 Lagrange Markers
    body.append('<ellipse cx="180" cy="240" rx="92" ry="82" fill="none" stroke="#38bdf8" stroke-width="0.8" stroke-dasharray="2 6" opacity="0.32" />')
    body.append('<ellipse cx="180" cy="240" rx="108" ry="96" fill="none" stroke="#2563eb" stroke-width="0.6" stroke-dasharray="1 8" opacity="0.22" />')
    body.append('<ellipse cx="540" cy="190" rx="60" ry="52" fill="none" stroke="#cbd5e1" stroke-width="0.8" stroke-dasharray="2 6" opacity="0.32" />')
    body.append('<ellipse cx="960" cy="240" rx="88" ry="78" fill="none" stroke="#fb923c" stroke-width="0.8" stroke-dasharray="2 6" opacity="0.32" />')
    body.append('<ellipse cx="960" cy="240" rx="104" ry="92" fill="none" stroke="#ea580c" stroke-width="0.6" stroke-dasharray="1 8" opacity="0.22" />')

    # Cislunar NRHO / L1 Gateway Marker & Telemetry Label
    body.append("""<!-- Cislunar & Hohmann Astrodynamics Markers -->
    <g font-family="Manrope, sans-serif" font-size="8.5" font-weight="600" letter-spacing="1">
        <circle cx="485" cy="175" r="4" fill="none" stroke="#f5c46e" stroke-width="0.9" opacity="0.75" />
        <circle cx="485" cy="175" r="1.4" fill="#f5c46e" opacity="0.95" />
        <text x="462" y="138" fill="#f5c46e" text-anchor="middle" opacity="0.88">L1 NRHO</text>
        <line x1="468" y1="142" x2="482" y2="169" stroke="#f5c46e" stroke-width="0.7" stroke-dasharray="2 2" opacity="0.65" />
        <circle cx="245" cy="215" r="2.8" fill="#38bdf8" opacity="0.85" />
        <circle cx="245" cy="265" r="2.8" fill="#e3735a" opacity="0.85" />
        <circle cx="895" cy="265" r="2.8" fill="#fb923c" opacity="0.85" />
    </g>""")
    body.append(f'<text x="355" y="138" fill="#f5c46e" font-family="Manrope, sans-serif" font-size="9" font-weight="600" text-anchor="middle" letter-spacing="1.2" opacity="0.88">{lbl_tli}</text>')
    body.append(f'<text x="570" y="388" fill="#e3735a" font-family="Manrope, sans-serif" font-size="9.5" font-weight="600" text-anchor="middle" letter-spacing="1.4" opacity="0.88">{lbl_tmi}</text>')

    # Earth-Moon Cislunar Corridor Loop
    body.append(f'<path id="{path_moon_id}" d="M245,215 C330,135 440,135 495,175 C440,205 330,225 245,215" fill="none" stroke="#f5c46e" stroke-width="2.2" stroke-dasharray="6 6" class="dash" />')
    body.append(f'<path d="M245,215 C330,135 440,135 495,175 C440,205 330,225 245,215" fill="none" stroke="#f5c46e" stroke-width="8" opacity="0.18" filter="url(#{pfx}planet-glow)" />')

    # Earth-Mars Interplanetary Corridor Loop
    body.append(f'<path id="{path_mars_id}" d="M245,265 C380,405 760,405 895,265 C760,340 380,340 245,265" fill="none" stroke="#e3735a" stroke-width="2.5" stroke-dasharray="8 8" class="dash" />')
    body.append(f'<path d="M245,265 C380,405 760,405 895,265 C760,340 380,340 245,265" fill="none" stroke="#e3735a" stroke-width="10" opacity="0.18" filter="url(#{pfx}planet-glow)" />')

    # 3. PLANET EARTH NODE (x=180, y=240, r=65)
    earth_clip_url = f"url(#{clip_id}-earth)"
    earth_group = f"""<!-- 3D Pure Vector Earth Node -->
    <g transform="translate(180, 240)">
        <!-- Outer Atmospheric Glow Halo -->
        <circle cx="0" cy="0" r="69" fill="none" stroke="#0284c7" stroke-width="6" opacity="0.22" />
        <g>
            <circle cx="0" cy="0" r="76" fill="none" stroke="#6BA4D9" stroke-width="1.2" stroke-dasharray="6 6" opacity="0.8" />
            <!-- Mini WNSS Station Icon in LEO -->
            <g transform="translate(0, -76)">
                <line x1="-7" y1="0" x2="7" y2="0" stroke="#e2f1f5" stroke-width="1.4" />
                <rect x="-8" y="-3.5" width="3" height="7" fill="#dfa438" />
                <rect x="5" y="-3.5" width="3" height="7" fill="#dfa438" />
                <circle cx="0" cy="0" r="2.4" fill="#2ecc71" />
            </g>
            <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="24s" repeatCount="indefinite" />
        </g>
        <g clip-path="{earth_clip_url}">
            <circle cx="0" cy="0" r="65" fill="url(#{pfx}earth-ocean-rad)" />
            <!-- Sunlit Ocean Specular Highlight -->
            <ellipse cx="-24" cy="-22" rx="28" ry="22" fill="#bae6fd" opacity="0.22" />
            <!-- Shallow Continental Shelves -->
            <path d="M-46,-42 C-34,-48 -20,-38 -22,-22 C-24,-10 -15,-4 -12,6 C-10,18 -18,32 -24,42 C-32,50 -42,42 -44,28 C-40,18 -36,10 -40,0 C-44,-10 -54,-16 -56,-28 C-58,-36 -52,-38 -46,-42 Z" fill="#38bdf8" opacity="0.28" />
            <path d="M0,-40 C14,-44 28,-36 32,-26 C35,-18 28,-12 34,-4 C40,6 44,22 38,36 C32,48 18,52 8,44 C6,34 12,22 14,10 C15,-2 8,-10 4,-20 C1,-28 -2,-32 0,-40 Z" fill="#38bdf8" opacity="0.24" />
            <!-- Realistic Continents with Biomes (Forest, Savanna, Mountain Relief) -->
            <path d="M-43,-39 C-35,-45 -24,-37 -26,-24 C-28,-12 -19,-6 -16,3 C-13,12 -20,25 -25,37 C-29,47 -36,41 -40,30 C-36,22 -32,14 -36,4 C-39,-5 -49,-11 -52,-23 C-55,-32 -48,-35 -43,-39 Z" fill="#14532d" opacity="0.9" />
            <path d="M-39,-34 C-32,-38 -25,-32 -27,-22 C-28,-14 -34,-12 -39,-18 C-44,-24 -44,-30 -39,-34 Z" fill="#16a34a" opacity="0.65" />
            <path d="M-34,-26 C-29,-30 -25,-25 -27,-18 C-30,-12 -35,-16 -34,-26 Z" fill="#a16207" opacity="0.5" />
            <path d="M-25,8 C-18,14 -20,26 -26,33 C-29,25 -26,16 -25,8 Z" fill="#22c55e" opacity="0.65" />
            <!-- Eastern Landmass (Eurasia / Africa silhouette) -->
            <path d="M2,-37 C13,-41 24,-35 28,-26 C30,-19 24,-15 28,-9 C35,-1 40,13 35,28 C31,42 18,49 10,43 C8,34 14,23 16,13 C18,3 12,-5 8,-13 C6,-21 0,-27 2,-37 Z" fill="#14532d" opacity="0.88" />
            <path d="M7,-31 C16,-34 24,-28 25,-19 C22,-13 13,-14 8,-21 C5,-25 4,-29 7,-31 Z" fill="#ca8a04" opacity="0.55" />
            <path d="M14,-3 C23,5 27,18 22,29 C17,22 15,11 14,-3 Z" fill="#15803d" opacity="0.65" />
            <!-- Polar Ice Caps -->
            <path d="M-38,-56 C-20,-64 10,-64 28,-56 C15,-51 -18,-50 -38,-56 Z" fill="#f8fafc" opacity="0.92" />
            <path d="M-32,58 C-12,64 14,64 32,58 C18,54 -14,54 -32,58 Z" fill="#f1f5f9" opacity="0.85" />
            <!-- Dynamic Weather Systems & Cyclone Swirls -->
            <path d="M-56,-14 C-36,-24 -12,-10 14,-19 C34,-27 48,-15 60,-6 C50,1 34,-10 14,-5 C-12,0 -36,-7 -56,-14 Z" fill="#ffffff" opacity="0.72" />
            <path d="M-46,16 C-22,6 4,19 28,10 C43,5 53,17 58,24 C48,27 33,21 14,27 C-6,31 -30,24 -46,16 Z" fill="#ffffff" opacity="0.62" />
            <path d="M-32,-42 C-12,-48 14,-40 38,-45 C28,-38 8,-35 -16,-38 Z" fill="#ffffff" opacity="0.55" />
            <path d="M-16,-4 C-9,-9 1,-8 5,-2 C0,3 -10,2 -13,-2 C-9,-5 -2,-5 1,-2" fill="none" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round" opacity="0.78" />
            <!-- Inner Atmospheric Fresnel Scattering -->
            <circle cx="0" cy="0" r="65" fill="url(#{pfx}earth-atmo)" />
            <!-- Realistic Spherical Terminator & Night Side -->
            <circle cx="0" cy="0" r="65" fill="url(#{pfx}earth-term)" />
            <!-- Twilight Scatter Belt along Terminator & Night City Lights -->
            <path d="M10,-64 C32,-30 34,25 8,64" fill="none" stroke="#1d4ed8" stroke-width="8" opacity="0.22" />
            <g fill="#fde68a" opacity="0.85">
                <circle cx="24" cy="-18" r="0.9" />
                <circle cx="28" cy="-14" r="1.2" />
                <circle cx="33" cy="-16" r="0.8" />
                <circle cx="26" cy="4" r="1.1" />
                <circle cx="31" cy="9" r="1.3" />
                <circle cx="28" cy="15" r="0.9" />
                <circle cx="38" cy="-2" r="1.0" />
                <circle cx="42" cy="3" r="0.8" />
            </g>
        </g>
        <circle cx="0" cy="0" r="65" fill="none" stroke="#38bdf8" stroke-width="2.0" opacity="0.78" filter="url(#{pfx}planet-glow)" />
        <circle cx="0" cy="0" r="65.8" fill="none" stroke="#e0f2fe" stroke-width="0.9" opacity="0.85" />
        <text x="0" y="92" fill="#fbf7f0" font-family="Manrope, sans-serif" font-size="12" font-weight="700" text-anchor="middle" letter-spacing="1.5">{lbl_earth_title}</text>
        <text x="0" y="108" fill="#6BA4D9" font-family="Manrope, sans-serif" font-size="10" font-weight="600" text-anchor="middle">{lbl_earth_sub}</text>
    </g>"""
    body.append(earth_group)

    # 4. MOON NODE & LUNAR BASE (x=540, y=190, r=38)
    moon_clip_url = f"url(#{clip_id}-moon)"
    moon_group = f"""<!-- 3D Pure Vector Moon Node -->
    <g transform="translate(540, 190)">
        <g>
            <circle cx="0" cy="0" r="48" fill="none" stroke="#f5c46e" stroke-width="1.2" stroke-dasharray="4 4" opacity="0.8" />
            <!-- Lunar Orbital Station Icon -->
            <g transform="translate(0, -48)">
                <line x1="-5" y1="0" x2="5" y2="0" stroke="#fffbeb" stroke-width="1.2" />
                <rect x="-6" y="-2.5" width="2.2" height="5" fill="#38bdf8" />
                <rect x="3.8" y="-2.5" width="2.2" height="5" fill="#38bdf8" />
                <circle cx="0" cy="0" r="2.0" fill="#ffd54f" />
            </g>
            <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="16s" repeatCount="indefinite" />
        </g>
        <g clip-path="{moon_clip_url}">
            <circle cx="0" cy="0" r="38" fill="url(#{pfx}moon-rad)" />
            <!-- Lunar Maria Basalt Plains (Mare Tranquillitatis, Imbrium, Serenitatis, Crisium) -->
            <path d="M-18,-22 C-8,-29 6,-25 12,-16 C16,-7 11,4 3,7 C-5,9 -15,5 -19,-3 C-23,-11 -22,-18 -18,-22 Z" fill="#334155" opacity="0.72" />
            <path d="M-12,-18 C-5,-22 4,-19 8,-12 C10,-6 6,1 0,3 C-6,4 -12,0 -14,-6 Z" fill="#1e293b" opacity="0.45" />
            <path d="M-28,-9 C-20,-14 -13,-8 -16,1 C-19,7 -27,5 -29,-2 Z" fill="#475569" opacity="0.65" />
            <path d="M-9,11 C1,9 11,15 9,23 C7,28 -3,29 -7,23 Z" fill="#334155" opacity="0.6" />
            <path d="M12,-10 C20,-14 27,-8 25,1 C23,7 15,5 12,-3 Z" fill="#1e293b" opacity="0.6" />
            <ellipse cx="22" cy="-16" rx="5.5" ry="4.2" fill="#1e293b" opacity="0.65" />
            <!-- Tycho & Copernicus Impact Craters with Ray Ejecta & Illuminated Rims -->
            <g stroke="#f8fafc" stroke-width="0.6" opacity="0.48" stroke-dasharray="2 2.5">
                <line x1="-6" y1="21" x2="18" y2="31" />
                <line x1="-6" y1="21" x2="-26" y2="27" />
                <line x1="-6" y1="21" x2="-18" y2="4" />
                <line x1="-6" y1="21" x2="12" y2="6" />
                <line x1="-6" y1="21" x2="-2" y2="35" />
            </g>
            <!-- Crater Rims (dark NW inner shadow, bright SE rim, central peak) -->
            <circle cx="-6" cy="21" r="4.2" fill="#64748b" stroke="#f8fafc" stroke-width="0.8" />
            <path d="M-9.5,19 A4,4 0 0,1 -3,18" fill="none" stroke="#1e293b" stroke-width="1.3" />
            <circle cx="-6" cy="21" r="1.1" fill="#f8fafc" />
            <circle cx="-13" cy="-5" r="3.4" fill="#64748b" stroke="#f1f5f9" stroke-width="0.7" />
            <path d="M-15.8,-6.5 A3.2,3.2 0 0,1 -10.5,-7.5" fill="none" stroke="#0f172a" stroke-width="1.1" />
            <circle cx="-13" cy="-5" r="0.9" fill="#e2e8f0" />
            <circle cx="-4" cy="-26" r="2.2" fill="#94a3b8" stroke="#f8fafc" stroke-width="0.6" />
            <circle cx="17" cy="12" r="2.6" fill="#475569" stroke="#cbd5e1" stroke-width="0.6" />
            <circle cx="-23" cy="13" r="1.9" fill="#64748b" stroke="#e2e8f0" stroke-width="0.5" />
            <!-- Sharp Airless Lunar Terminator Shadow -->
            <circle cx="0" cy="0" r="38" fill="url(#{pfx}moon-term)" />
            <!-- South Pole Aitken Basin Research Base Beacon -->
            <circle cx="3" cy="33" r="2.2" fill="#f5c46e" opacity="0.9" />
            <circle cx="3" cy="33" r="1.0" fill="#ffffff" />
        </g>
        <circle cx="0" cy="0" r="38" fill="none" stroke="#e2e8f0" stroke-width="1.1" opacity="0.8" />
        <text x="0" y="64" fill="#fbf7f0" font-family="Manrope, sans-serif" font-size="12" font-weight="700" text-anchor="middle" letter-spacing="1.5">{lbl_moon_title}</text>
        <text x="0" y="80" fill="#f5c46e" font-family="Manrope, sans-serif" font-size="10" font-weight="600" text-anchor="middle">{lbl_moon_sub}</text>
    </g>"""
    body.append(moon_group)

    # 5. MARS NODE & EXPEDITION CORRIDOR (x=960, y=240, r=62)
    mars_clip_url = f"url(#{clip_id}-mars)"
    mars_group = f"""<!-- 3D Pure Vector Mars Node -->
    <g transform="translate(960, 240)">
        <!-- Thin Butterscotch Dusty Atmospheric Limb Halo -->
        <circle cx="0" cy="0" r="65.5" fill="none" stroke="#ea580c" stroke-width="5" opacity="0.18" />
        <g>
            <circle cx="0" cy="0" r="74" fill="none" stroke="#e3735a" stroke-width="1.2" stroke-dasharray="6 6" opacity="0.8" />
            <!-- Mars Base Orbital Mother Station Icon -->
            <g transform="translate(0, -74)">
                <line x1="-6" y1="0" x2="6" y2="0" stroke="#fed7aa" stroke-width="1.3" />
                <rect x="-7" y="-3" width="2.5" height="6" fill="#38bdf8" />
                <rect x="4.5" y="-3" width="2.5" height="6" fill="#38bdf8" />
                <circle cx="0" cy="0" r="2.3" fill="#ff7043" />
            </g>
            <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="28s" repeatCount="indefinite" />
        </g>
        <g clip-path="{mars_clip_url}">
            <circle cx="0" cy="0" r="62" fill="url(#{pfx}mars-rad)" />
            <!-- Northern Lowlands & Bright Ochre Tharsis Bulge -->
            <ellipse cx="-26" cy="-12" rx="26" ry="20" fill="#fb923c" opacity="0.35" />
            <!-- Dark Basalt Albedo Regions (Syrtis Major, Acidalia Planitia, Sinus Meridiani) -->
            <path d="M-24,-14 C-14,-26 6,-21 16,-11 C25,3 18,19 5,25 C-10,29 -28,21 -35,6 C-38,-5 -29,-9 -24,-14 Z" fill="#451a03" opacity="0.65" />
            <path d="M8,-34 C20,-40 35,-31 39,-18 C41,-8 33,-4 26,-8 C20,-14 12,-25 8,-34 Z" fill="#3c1404" opacity="0.62" />
            <path d="M-44,-4 C-34,-11 -26,-4 -29,6 C-33,16 -45,13 -46,3 Z" fill="#451a03" opacity="0.58" />
            <ellipse cx="14" cy="34" rx="18" ry="10" fill="#7c2d12" opacity="0.5" />
            <!-- Valles Marineris Rift Canyon System (Main Chasma, Tributaries & Sunlit South Rim) -->
            <path d="M-32,3 C-18,7 -4,8 12,4 C24,1 35,-2 44,-5" fill="none" stroke="#fed7aa" stroke-width="1.6" stroke-linecap="round" opacity="0.55" />
            <path d="M-32,2 C-18,6 -4,7 12,3 C24,0 35,-3 44,-6" fill="none" stroke="#260c02" stroke-width="2.8" stroke-linecap="round" opacity="0.88" />
            <path d="M-26,0 L-20,4 M-12,7 L-6,11 M4,5 L10,1 M20,1 L26,5" stroke="#3c1404" stroke-width="1.1" stroke-linecap="round" opacity="0.75" />
            <!-- Tharsis Montes & Olympus Mons Shield Volcanoes with Calderas -->
            <ellipse cx="-35" cy="-17" rx="9.5" ry="6.5" fill="#9a3412" opacity="0.7" />
            <ellipse cx="-34" cy="-16.5" rx="7" ry="4.8" fill="#fdba74" opacity="0.35" />
            <ellipse cx="-35" cy="-17" rx="3.2" ry="2.0" fill="#260c02" opacity="0.85" />
            <ellipse cx="-35" cy="-17" rx="1.4" ry="0.9" fill="#ea580c" opacity="0.75" />
            <!-- Ascraeus, Pavonis, Arsia Mons chain -->
            <circle cx="-21" cy="-11" r="2.8" fill="#7c2d12" stroke="#fdba74" stroke-width="0.4" opacity="0.75" />
            <circle cx="-25" cy="-4" r="2.6" fill="#7c2d12" stroke="#fdba74" stroke-width="0.4" opacity="0.75" />
            <circle cx="-29" cy="3" r="2.8" fill="#7c2d12" stroke="#fdba74" stroke-width="0.4" opacity="0.75" />
            <!-- Spiral North Polar Water/CO2 Ice Cap & Chasma Boreale -->
            <path d="M-22,-55 C-8,-62 14,-62 28,-54 C20,-49 6,-47 -8,-49 C-16,-50 -20,-52 -22,-55 Z" fill="#f0fdfa" opacity="0.95" />
            <path d="M-14,-56 C-4,-59 10,-59 18,-55" fill="none" stroke="#99f6e4" stroke-width="1.0" opacity="0.7" />
            <ellipse cx="2" cy="59" rx="16" ry="4" fill="#fff7ed" opacity="0.75" />
            <!-- High-Altitude Dust Storm Fronts -->
            <path d="M-50,22 C-30,15 0,32 30,24 C45,20 54,30 58,35 C48,38 25,32 -5,38 C-30,42 -45,32 -50,22 Z" fill="#fed7aa" opacity="0.28" />
            <!-- Atmospheric Rim Scattering & Spherical Terminator Shadow -->
            <circle cx="0" cy="0" r="62" fill="url(#{pfx}mars-atmo)" />
            <circle cx="0" cy="0" r="62" fill="url(#{pfx}mars-term)" />
            <!-- Mars Surface Expedition Habitat & Spirit II Rover Target Beacon -->
            <circle cx="2" cy="-12" r="6" fill="none" stroke="#f5c46e" stroke-width="0.9" stroke-dasharray="2 2" opacity="0.85" />
            <circle cx="2" cy="-12" r="2.2" fill="#f5c46e" />
            <circle cx="2" cy="-12" r="0.9" fill="#ffffff" />
        </g>
        <circle cx="0" cy="0" r="62" fill="none" stroke="#fb923c" stroke-width="1.8" opacity="0.65" filter="url(#{pfx}planet-glow)" />
        <circle cx="0" cy="0" r="62.8" fill="none" stroke="#fed7aa" stroke-width="0.8" opacity="0.75" />
        <text x="0" y="92" fill="#fbf7f0" font-family="Manrope, sans-serif" font-size="12" font-weight="700" text-anchor="middle" letter-spacing="1.5">{lbl_mars_title}</text>
        <text x="0" y="108" fill="#e3735a" font-family="Manrope, sans-serif" font-size="10" font-weight="600" text-anchor="middle">{lbl_mars_sub}</text>
    </g>"""
    body.append(mars_group)

    # 6. Interplanetary Ships in Transit (Cruising along cyclic loops outside planets)
    mars_ship = """<!-- Interplanetary Deep-Space Starship / Mars Cycler -->
    <g>
        <!-- Ion / Nuclear-Thermal Blue Exhaust Plume -->
        <polygon points="-17,0 -32,-4 -27,0 -32,4" fill="#38bdf8" opacity="0.45" />
        <polygon points="-17,0 -25,-2 -22,0 -25,2" fill="#e0f2fe" opacity="0.85" />
        <!-- Aft Engine Cluster & Propellant Tank Section -->
        <polygon points="-14,-4 -18,-6.5 -18,6.5 -14,4" fill="#475569" stroke="#1e293b" stroke-width="0.6" />
        <!-- Deep-Space Radiators (Aft) -->
        <polygon points="-14,-4.5 -20,-11 -10,-11 -7,-4.5" fill="#cbd5e1" stroke="#475569" stroke-width="0.6" />
        <polygon points="-14,4.5 -20,11 -10,11 -7,4.5" fill="#94a3b8" stroke="#475569" stroke-width="0.6" />
        <!-- Solar Array Wings (Mid-Hull) -->
        <rect x="-5" y="-15" width="9" height="10" rx="0.8" fill="#17386e" stroke="#dfa438" stroke-width="0.7" />
        <line x1="-0.5" y1="-15" x2="-0.5" y2="-5" stroke="#f5c46e" stroke-width="0.5" />
        <rect x="-5" y="5" width="9" height="10" rx="0.8" fill="#17386e" stroke="#dfa438" stroke-width="0.7" />
        <line x1="-0.5" y1="5" x2="-0.5" y2="15" stroke="#f5c46e" stroke-width="0.5" />
        <!-- Cylindrical Starship Hull & Conical Nose Fairing with Black TPS Belly -->
        <path d="M-14,-4.5 L7,-4.5 C13,-4.5 18,-2 20,0 C18,2 13,4.5 7,4.5 L-14,4.5 Z" fill="#f1f5f9" stroke="#1e3a5f" stroke-width="1.0" />
        <path d="M-14,1.5 L18,1.5 C16,3.5 12,4.5 7,4.5 L-14,4.5 Z" fill="#1e293b" opacity="0.85" />
        <!-- Forward Canards & Aft Delta Fins -->
        <polygon points="10,-4 14,-7.5 16,-3.5" fill="#c95a41" />
        <polygon points="10,4 14,7.5 16,3.5" fill="#c95a41" />
        <!-- Habitation Ring Collar & Viewport Windows -->
        <rect x="-7" y="-5" width="3" height="10" rx="0.8" fill="#f5c46e" stroke="#784908" stroke-width="0.5" />
        <circle cx="6" cy="-1" r="1.6" fill="#38bdf8" />
        <circle cx="11" cy="-1" r="1.2" fill="#38bdf8" />
        <animateMotion dur="22s" repeatCount="indefinite" rotate="auto">
            <mpath href="#""" + path_mars_id + """" />
        </animateMotion>
    </g>"""
    body.append(mars_ship)

    moon_ship = """<!-- Cislunar Crew Transport Vessel (Orion / translunar spacecraft) -->
    <g>
        <!-- Translunar Injection Plume -->
        <polygon points="-10,0 -20,-3 -17,0 -20,3" fill="#7dd3fc" opacity="0.55" />
        <!-- X-Wing Solar Array Panels -->
        <line x1="-5" y1="-11" x2="-3" y2="11" stroke="#cbd5e1" stroke-width="1.1" />
        <rect x="-8" y="-12" width="6" height="6" rx="0.6" fill="#17386e" stroke="#dfa438" stroke-width="0.6" />
        <rect x="-6" y="6" width="6" height="6" rx="0.6" fill="#17386e" stroke="#dfa438" stroke-width="0.6" />
        <!-- Cylindrical Service Module -->
        <polygon points="-8,-2.5 -11,-4.5 -11,4.5 -8,2.5" fill="#334155" />
        <rect x="-8" y="-4" width="8" height="8" rx="0.8" fill="#cbd5e1" stroke="#1e3a5f" stroke-width="0.8" />
        <rect x="-6.5" y="-3.5" width="3" height="7" fill="#f5c46e" />
        <!-- Conical Crew Module -->
        <polygon points="0,-4.5 9,-1.8 9,1.8 0,4.5" fill="#ffffff" stroke="#0f2942" stroke-width="0.9" />
        <circle cx="4" cy="-0.8" r="1.3" fill="#38bdf8" />
        <animateMotion dur="12s" repeatCount="indefinite" rotate="auto">
            <mpath href="#""" + path_moon_id + """" />
        </animateMotion>
    </g>"""
    body.append(moon_ship)

    # 7. HUD Mission Status Header
    hud_header_svg = f"""<!-- HUD Mission Status Header -->
    <g font-family="Manrope, sans-serif" font-size="11" font-weight="700" letter-spacing="1.5">
        <rect x="310" y="20" width="540" height="32" rx="16" fill="#04121a" stroke="#e3735a" stroke-width="1.2" opacity="0.95" />
        <circle cx="332" cy="36" r="3" fill="#e3735a" />
        <circle cx="828" cy="36" r="3" fill="#f5c46e" />
        <text x="580" y="41" fill="#fbf7f0" text-anchor="middle">{hud_header}</text>
    </g>"""
    body.append(hud_header_svg)

    inner_content = "\n".join(body)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" class="ill" viewBox="0 0 1160 480">
{defs}
    <g clip-path="url(#{clip_id})">
{inner_content}
    </g>
</svg>"""


# ==============================================================================
# INJECTION AND LINKING INTO HTML
# ==============================================================================
def update_space_page(file_path: Path, lang: str = "en") -> None:
    content = file_path.read_text(encoding="utf-8")

    if lang == "hu":
        station_alt = "Waikiki Nemzeti Űrállomás pályamenti komplexum és telemetriai diagram"
        corridor_alt = "Föld, Hold és Mars bolygóközi transzferfolyosó térkép"
    else:
        station_alt = "Waikiki National Space Station Orbital Complex and Telemetry Diagram"
        corridor_alt = "Earth Moon and Mars Interplanetary Transfer Corridor Map"

    station_img = f'<img class="ill" src="../icons/space/station-{lang}.svg" alt="{station_alt}" width="1160" height="520" />'
    corridor_img = f'<img class="ill" src="../icons/space/corridor-{lang}.svg" alt="{corridor_alt}" width="1160" height="480" />'

    # Replace SVG or existing img in #station section
    station_pattern = re.compile(
        r'(<section id="station"[^>]*>.*?<div class="ill-panel">\s*)(?:<svg.*?</svg>|<img[^>]*class="ill"[^>]*>)?(\s*<div class="ill-caption">)',
        re.DOTALL,
    )
    if not station_pattern.search(content):
        raise ValueError(f"Could not find #station pattern in {file_path}")
    content = station_pattern.sub(r'\1' + station_img + r'\2', content)

    # Replace SVG or existing img in #lunar-mars section
    lunar_pattern = re.compile(
        r'(<section id="lunar-mars"[^>]*>.*?<div class="ill-panel">\s*)(?:<svg.*?</svg>|<img[^>]*class="ill"[^>]*>)?(\s*<div class="ill-caption">)',
        re.DOTALL,
    )
    if not lunar_pattern.search(content):
        raise ValueError(f"Could not find #lunar-mars pattern in {file_path}")
    content = lunar_pattern.sub(r'\1' + corridor_img + r'\2', content)

    # Clean formatting
    sys.path.insert(0, str(ROOT / "scripts"))
    from build_pages import format_and_remove_empty_lines

    formatted = format_and_remove_empty_lines(content)
    file_path.write_text(formatted, encoding="utf-8")
    print(f"Updated and formatted {file_path.relative_to(ROOT)}")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    print("Generating standalone Space Research SVGs...")
    for lang in ("en", "hu"):
        station_svg = build_station_svg(lang)
        station_svg = "\n".join(line for line in station_svg.splitlines() if line.strip())
        station_file = OUT_DIR / f"station-{lang}.svg"
        station_file.write_text(station_svg + "\n", encoding="utf-8")
        print(f"  Saved {station_file.relative_to(ROOT)} ({len(station_svg)/1024:.1f} KB)")

        corridor_svg = build_lunar_mars_svg(lang)
        corridor_svg = "\n".join(line for line in corridor_svg.splitlines() if line.strip())
        corridor_file = OUT_DIR / f"corridor-{lang}.svg"
        corridor_file.write_text(corridor_svg + "\n", encoding="utf-8")
        print(f"  Saved {corridor_file.relative_to(ROOT)} ({len(corridor_svg)/1024:.1f} KB)")

    en_file = ROOT / "en" / "space-research.html"
    hu_file = ROOT / "hu" / "space-research.html"
    update_space_page(en_file, "en")
    update_space_page(hu_file, "hu")
    print("Space research SVGs successfully generated and linked!")


if __name__ == "__main__":
    main()
