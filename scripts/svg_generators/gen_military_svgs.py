#!/usr/bin/env python3
"""
Generate animated SVG illustrations for military.html.

Generates:
1. icons/military/missile-defense-en.svg & missile-defense-hu.svg (1160x520) - Transborder Missile Defense System

Shows the layered engagement architecture: space-based IR early warning satellites, early warning and
X-band radars, a command center data network, and three intercept tiers (midcourse exo-atmospheric,
terminal high endo-atmospheric and low-altitude point defense) engaging an ICBM, a short-range ballistic
missile and a cruise missile in a synchronized, looping SMIL animation.

Links standalone SVGs into en/military.html and hu/military.html (#doctrine section) via <img> tags.
"""

from __future__ import annotations

import math
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

OUT_DIR = ROOT / "icons" / "military"

W, H = 1160, 520
GROUND_Y = 410
KARMAN_Y = 140
ENDO_Y = 280
CYCLE = 12  # seconds per engagement loop

THREAT = "#ff6a4d"
THREAT_SOFT = "#e3735a"
INTERCEPTOR = "#8fd3ff"
GOLD = "#f5c46e"
BLUE = "#6BA4D9"
GREEN = "#2ecc71"
INK = "#04121a"


def n(val: float) -> str:
    if isinstance(val, int):
        return str(val)
    return f"{val:.1f}".rstrip("0").rstrip(".")


def lerp(a: tuple[float, float], b: tuple[float, float], t: float) -> tuple[float, float]:
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def quad_split(p0, p1, p2, t):
    """Return the control points of a quadratic Bezier truncated at parameter t (de Casteljau)."""
    q1 = lerp(p0, p1, t)
    r1 = lerp(p1, p2, t)
    end = lerp(q1, r1, t)
    return p0, q1, end


def quad_d(p0, p1, p2) -> str:
    return f"M{n(p0[0])},{n(p0[1])} Q{n(p1[0])},{n(p1[1])} {n(p2[0])},{n(p2[1])}"


def wedge(cx: float, cy: float, r: float, a0: float, a1: float) -> str:
    """Pie wedge path between angles a0 and a1 (degrees, SVG orientation)."""
    x0 = cx + r * math.cos(math.radians(a0))
    y0 = cy + r * math.sin(math.radians(a0))
    x1 = cx + r * math.cos(math.radians(a1))
    y1 = cy + r * math.sin(math.radians(a1))
    return f"M{n(cx)},{n(cy)} L{n(x0)},{n(y0)} A{n(r)},{n(r)} 0 0 1 {n(x1)},{n(y1)} Z"


def tip(pivot: tuple[float, float], angle: float, length: float) -> tuple[float, float]:
    return (
        pivot[0] + length * math.cos(math.radians(angle)),
        pivot[1] + length * math.sin(math.radians(angle)),
    )


def kt(*vals: float) -> str:
    return ";".join(n(v) if not isinstance(v, str) else v for v in vals)


# ==============================================================================
# ENGAGEMENT (threat + interceptor + intercept flash), fully synchronized via SMIL
# ==============================================================================
def engagement(
    uid: str,
    pfx: str,
    threat_d: str,
    interceptor_d: str,
    hit: tuple[float, float],
    begin: float,
    t_launch: float,
    t_hit: float,
    label: str,
    threat_scale: float = 1.0,
    interceptor_scale: float = 1.0,
) -> str:
    dur = f"{CYCLE}s"
    beg = f"{n(begin)}s"
    fade = min(t_hit + 0.14, 0.98)
    common = f'dur="{dur}" begin="{beg}" repeatCount="indefinite"'
    return f"""<!-- Engagement: {uid} -->
    <g>
        <path id="{uid}-threat" d="{threat_d}" fill="none" stroke="none" />
        <path id="{uid}-int" d="{interceptor_d}" fill="none" stroke="none" />
        <!-- Threat exhaust trail -->
        <path d="{threat_d}" pathLength="1" fill="none" stroke="{THREAT}" stroke-width="6" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0.2">
            <animate attributeName="stroke-dashoffset" values="1;0;0" keyTimes="0;{n(t_hit)};1" {common} />
            <animate attributeName="opacity" values="0.2;0.2;0;0" keyTimes="0;{n(t_hit)};{n(fade)};1" {common} />
        </path>
        <path d="{threat_d}" pathLength="1" fill="none" stroke="{THREAT}" stroke-width="1.9" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0.92">
            <animate attributeName="stroke-dashoffset" values="1;0;0" keyTimes="0;{n(t_hit)};1" {common} />
            <animate attributeName="opacity" values="0.92;0.92;0;0" keyTimes="0;{n(t_hit)};{n(fade)};1" {common} />
        </path>
        <!-- Interceptor smoke trail -->
        <path d="{interceptor_d}" pathLength="1" fill="none" stroke="#e8f6ff" stroke-width="5.5" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0.18">
            <animate attributeName="stroke-dashoffset" values="1;1;0;0" keyTimes="0;{n(t_launch)};{n(t_hit)};1" {common} />
            <animate attributeName="opacity" values="0.18;0.18;0;0" keyTimes="0;{n(t_hit)};{n(fade)};1" {common} />
        </path>
        <path d="{interceptor_d}" pathLength="1" fill="none" stroke="{INTERCEPTOR}" stroke-width="1.9" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0.96">
            <animate attributeName="stroke-dashoffset" values="1;1;0;0" keyTimes="0;{n(t_launch)};{n(t_hit)};1" {common} />
            <animate attributeName="opacity" values="0.96;0.96;0;0" keyTimes="0;{n(t_hit)};{n(fade)};1" {common} />
        </path>
        <!-- Hostile missile (realistic multi-stage airframe, interstage bands, nozzle & Mach plume) -->
        <g opacity="0">
            <g transform="scale({n(threat_scale)})">
                <!-- Outer orange-red exhaust plume & inner white-hot Mach core -->
                <path d="M-13,0 L-28,-4.2 L-22,0 L-28,4.2 Z" fill="#ff6a2b" opacity="0.85" class="flicker" />
                <path d="M-13,0 L-22,-2.2 L-18,0 L-22,2.2 Z" fill="#fff8d6" class="flicker" />
                <!-- Rocket motor nozzle -->
                <polygon points="-13.5,-1.8 -11.5,-2.4 -11.5,2.4 -13.5,1.8" fill="#2c3539" />
                <!-- Cylindrical missile body with metallic shading -->
                <path d="M-11.5,-2.7 L5.5,-2.7 L13,0 L5.5,2.7 L-11.5,2.7 Z" fill="url(#{pfx}-missile-body)" stroke="#5c1912" stroke-width="0.6" />
                <!-- Swept tail control fins -->
                <path d="M-11.5,-2.7 L-15.5,-6.2 L-8,-2.7 Z M-11.5,2.7 L-15.5,6.2 L-8,2.7 Z" fill="#b02e20" stroke="#4a110b" stroke-width="0.4" />
                <!-- Interstage ring & telemetry band -->
                <line x1="-2" y1="-2.7" x2="-2" y2="2.7" stroke="#5c1912" stroke-width="0.8" />
                <line x1="2.5" y1="-2.7" x2="2.5" y2="2.7" stroke="#c0392b" stroke-width="0.7" />
                <!-- Re-entry vehicle warhead nosecone -->
                <path d="M5.5,-2.7 L13,0 L5.5,2.7 Z" fill="{THREAT}" />
                <path d="M5.5,-1.4 L11.5,0 L5.5,0.2 Z" fill="#ffb8a8" opacity="0.65" />
            </g>
            <animate attributeName="opacity" calcMode="discrete" values="1;0" keyTimes="0;{n(t_hit)}" {common} />
            <animateMotion calcMode="linear" keyPoints="0;1;1" keyTimes="0;{n(t_hit)};1" rotate="auto" {common}>
                <mpath href="#{uid}-threat" />
            </animateMotion>
        </g>
        <!-- Kinetic Interceptor (multi-stage booster + EKV kill vehicle nosecone + DACS thrusters) -->
        <g opacity="0">
            <g transform="scale({n(interceptor_scale)})">
                <!-- Solid-fuel booster plume -->
                <path d="M-11,0 L-23,-3.2 L-18,0 L-23,3.2 Z" fill="#38bdf8" opacity="0.8" class="flicker" />
                <path d="M-11,0 L-18,-1.8 L-15,0 L-18,1.8 Z" fill="#ffffff" class="flicker" />
                <!-- Booster nozzle -->
                <polygon points="-11,-1.4 -9.5,-2 -9.5,2 -11,1.4" fill="#1e3a52" />
                <!-- Interceptor airframe -->
                <path d="M-9.5,-2.1 L4.5,-2.1 L11,0 L4.5,2.1 L-9.5,2.1 Z" fill="url(#{pfx}-int-body)" stroke="#123d6b" stroke-width="0.6" />
                <!-- Aerodynamic grid/delta fins -->
                <path d="M-9.5,-2.1 L-12.8,-5 L-6.5,-2.1 Z M-9.5,2.1 L-12.8,5 L-6.5,2.1 Z" fill="{BLUE}" stroke="#0f2e52" stroke-width="0.4" />
                <!-- Kill vehicle separation collar -->
                <line x1="1" y1="-2.1" x2="1" y2="2.1" stroke="{GOLD}" stroke-width="0.9" />
                <!-- Kinetic warhead tip -->
                <path d="M4.5,-2.1 L11,0 L4.5,2.1 Z" fill="#bae6fd" />
            </g>
            <animate attributeName="opacity" calcMode="discrete" values="0;1;0" keyTimes="0;{n(t_launch)};{n(t_hit)}" {common} />
            <animateMotion calcMode="linear" keyPoints="0;0;1;1" keyTimes="0;{n(t_launch)};{n(t_hit)};1" rotate="auto" {common}>
                <mpath href="#{uid}-int" />
            </animateMotion>
        </g>
        <!-- Intercept flash -->
        <g transform="translate({n(hit[0])}, {n(hit[1])})">
            <circle r="0" fill="#fff4d6" opacity="0" filter="url(#{pfx}-glow)">
                <animate attributeName="r" values="0;0;14;20;20" keyTimes="0;{n(t_hit)};{n(t_hit + 0.02)};{n(t_hit + 0.08)};1" {common} />
                <animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{n(t_hit)};{n(t_hit + 0.01)};{n(t_hit + 0.08)};1" {common} />
            </circle>
            <circle r="0" fill="none" stroke="{GOLD}" stroke-width="2" opacity="0">
                <animate attributeName="r" values="0;0;38;38" keyTimes="0;{n(t_hit)};{n(t_hit + 0.1)};1" {common} />
                <animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{n(t_hit)};{n(t_hit + 0.005)};{n(t_hit + 0.1)};1" {common} />
            </circle>
            <circle r="0" fill="none" stroke="#ffffff" stroke-width="1" opacity="0">
                <animate attributeName="r" values="0;0;24;24" keyTimes="0;{n(t_hit)};{n(t_hit + 0.07)};1" {common} />
                <animate attributeName="opacity" values="0;0;0.9;0;0" keyTimes="0;{n(t_hit)};{n(t_hit + 0.005)};{n(t_hit + 0.07)};1" {common} />
            </circle>
            <text x="0" y="-26" fill="{GOLD}" font-size="10" font-weight="800" letter-spacing="1.4" text-anchor="middle" opacity="0">{label}
                <animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{n(t_hit)};{n(t_hit + 0.01)};{n(t_hit + 0.12)};{n(t_hit + 0.16)};1" {common} />
            </text>
        </g>
    </g>"""


# ==============================================================================
# TRANSBORDER MISSILE DEFENSE SVG (1160 x 520)
# ==============================================================================
def build_missile_defense_svg(lang: str = "en") -> str:
    is_hu = lang == "hu"
    pfx = "md-hu" if is_hu else "md-en"

    if is_hu:
        hud_title = "HATÁRON ÁTÍVELŐ RAKÉTAVÉDELEM · 132 MRD ₩"
        hud_status = "MINDEN RÉTEG AKTÍV"
        karman = "KÁRMÁN-VONAL · 100 KM"
        endo = "SZTRATOSZFÉRA · 40 KM"
        tiers = [
            ("FELSŐ RÉTEG · PÁLYAKÖZÉPI", "LÉGKÖRÖN KÍVÜL · ICBM", INTERCEPTOR),
            ("KÖZÉPSŐ RÉTEG · ZÁRÓFÁZIS", "MAGAS LÉGKÖR · SRBM", GOLD),
            ("ALSÓ RÉTEG · PONTVÉDELEM", "ALACSONY MAGASSÁG · CIRKÁLÓRAKÉTA", GREEN),
        ]
        sat_label = "IR ELŐREJELZŐ MŰHOLD"
        dome_text = "HATÁRON ÁTÍVELŐ VÉDŐERNYŐ"
        intercept = "ELFOGÁS"
        lbl_launch = "ELLENSÉGES|INDÍTÓHELYEK"
        lbl_border = "HATÁR"
        lbl_xband = "X-SÁVÚ|RADAR"
        lbl_point = "PONTVÉDELMI|INDÍTÓ"
        lbl_terminal = "ZÁRÓFÁZISÚ|ÜTEG"
        lbl_c2 = "PARANCSNOKI|KÖZPONT"
        lbl_silo = "ELFOGÓ|SILÓK"
        lbl_city = "VÉDETT|VÁROS"
        lbl_ewr = "KORAI ELŐREJELZŐ|RADAR"
        legend = [("FENYEGETÉS", "threat"), ("ELFOGÓ RAKÉTA", "int"), ("ADATKAPCSOLAT", "link")]
        badge_l1 = "TÖBBRÉTEGŰ ELFOGÁS"
        badge_l2 = "SRBM-TŐL ICBM-IG · 3 RÉTEG"
        badge_r1 = "INTEGRÁLT ÉRZÉKELŐHÁLÓZAT"
        badge_r2 = "RADAROK · ŰRALAPÚ IR SZENZOROK"
    else:
        hud_title = "TRANSBORDER MISSILE DEFENSE · ₩132 BILLION"
        hud_status = "ALL LAYERS ACTIVE"
        karman = "KÁRMÁN LINE · 100 KM"
        endo = "STRATOSPHERE · 40 KM"
        tiers = [
            ("UPPER TIER · MIDCOURSE", "EXO-ATMOSPHERIC · ICBM", INTERCEPTOR),
            ("MIDDLE TIER · TERMINAL", "HIGH ATMOSPHERE · SRBM", GOLD),
            ("LOWER TIER · POINT DEFENSE", "LOW ALTITUDE · CRUISE MISSILE", GREEN),
        ]
        sat_label = "IR EARLY WARNING SATELLITE"
        dome_text = "TRANSBORDER DEFENSE UMBRELLA"
        intercept = "INTERCEPT"
        lbl_launch = "HOSTILE|LAUNCH SITES"
        lbl_border = "BORDER"
        lbl_xband = "X-BAND|RADAR"
        lbl_point = "POINT DEFENSE|LAUNCHER"
        lbl_terminal = "TERMINAL|BATTERY"
        lbl_c2 = "COMMAND|CENTER"
        lbl_silo = "INTERCEPTOR|SILOS"
        lbl_city = "PROTECTED|CITY"
        lbl_ewr = "EARLY WARNING|RADAR"
        legend = [("THREAT", "threat"), ("INTERCEPTOR", "int"), ("DATA LINK", "link")]
        badge_l1 = "MULTI-LAYER INTERCEPT"
        badge_l2 = "SRBM TO ICBM · 3 TIERS"
        badge_r1 = "INTEGRATED SENSOR NETWORK"
        badge_r2 = "RADARS · SPACE-BASED IR SENSORS"

    rng = random.Random(132)
    clip_id = f"{pfx}-clip"

    # Key geometry
    icbm_tel_x, srbm_tel_x = 78, 196
    border_x = 330
    xband_x, point_x, terminal_x, c2_x, silo_x, city_x, ewr_x = 410, 515, 640, 762, 884, 990, 1092
    sat1, sat2 = (250, 74), (872, 70)

    icbm_p0, icbm_p1, icbm_p2 = (icbm_tel_x, 368), (560, -200), (1000, 384)
    srbm_p0, srbm_p1, srbm_p2 = (srbm_tel_x, 384), (470, 70), (c2_x, 392)
    icbm_t, srbm_t = 0.6, 0.62

    icbm_cut = quad_split(icbm_p0, icbm_p1, icbm_p2, icbm_t)
    srbm_cut = quad_split(srbm_p0, srbm_p1, srbm_p2, srbm_t)
    icbm_hit, srbm_hit = icbm_cut[2], srbm_cut[2]

    terminal_pivot = (terminal_x + 10, GROUND_Y - 16)
    terminal_angle, terminal_len = -125, 34
    terminal_tip = tip(terminal_pivot, terminal_angle, terminal_len)
    point_pivot = (point_x + 8, GROUND_Y - 15)
    point_angle, point_len = -145, 24
    point_tip = tip(point_pivot, point_angle, point_len)
    silo_launch = (silo_x, GROUND_Y - 4)

    cruise_hit = (452, 366)
    cruise_d = f"M-30,348 C90,346 260,364 {n(cruise_hit[0])},{n(cruise_hit[1])}"
    gbi_d = (
        f"M{n(silo_launch[0])},{n(silo_launch[1])} C{n(silo_launch[0])},250 "
        f"{n(icbm_hit[0] + 120)},{n(icbm_hit[1] + 40)} {n(icbm_hit[0])},{n(icbm_hit[1])}"
    )
    terminal_d = (
        f"M{n(terminal_tip[0])},{n(terminal_tip[1])} C{n(terminal_tip[0] - 22)},{n(terminal_tip[1] - 46)} "
        f"{n(srbm_hit[0] + 40)},{n(srbm_hit[1] + 34)} {n(srbm_hit[0])},{n(srbm_hit[1])}"
    )
    point_d = (
        f"M{n(point_tip[0])},{n(point_tip[1])} C{n(point_tip[0] - 20)},{n(point_tip[1] - 16)} "
        f"{n(cruise_hit[0] + 26)},{n(cruise_hit[1] - 6)} {n(cruise_hit[0])},{n(cruise_hit[1])}"
    )

    defs = f"""    <defs>
        <clipPath id="{clip_id}">
            <rect width="{W}" height="{H}" />
        </clipPath>
        <pattern id="{pfx}-aesa-grid" width="4" height="4" patternUnits="userSpaceOnUse">
            <rect width="3.4" height="3.4" fill="none" stroke="#9fe0ff" stroke-width="0.45" stroke-opacity="0.55" />
        </pattern>
        <style>
            @keyframes twinkle {{ 0%, 100% {{ opacity: 0.25; }} 50% {{ opacity: 1; }} }}
            @keyframes dash {{ to {{ stroke-dashoffset: -40; }} }}
            @keyframes dashSlow {{ to {{ stroke-dashoffset: -60; }} }}
            @keyframes pulse {{ 0% {{ transform: scale(0.6); opacity: 0.9; }} 70% {{ transform: scale(1.8); opacity: 0; }} 100% {{ opacity: 0; }} }}
            @keyframes coneScan {{ 0%, 100% {{ opacity: 0.55; }} 50% {{ opacity: 1; }} }}
            @keyframes flicker {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.55; }} }}
            @keyframes blink {{ 0%, 60%, 100% {{ opacity: 1; }} 70%, 90% {{ opacity: 0.2; }} }}
            .twinkle {{ animation: twinkle 3.2s ease-in-out infinite; }}
            .twinkle:nth-of-type(2n) {{ animation-duration: 4.5s; animation-delay: 0.8s; }}
            .twinkle:nth-of-type(3n) {{ animation-duration: 2.8s; animation-delay: 1.5s; }}
            .dash {{ animation: dash 2.5s linear infinite; }}
            .dash-slow {{ animation: dashSlow 6s linear infinite; }}
            .pulse {{ transform-box: fill-box; transform-origin: center; animation: pulse 2.6s ease-out infinite; }}
            .cone {{ animation: coneScan 3.6s ease-in-out infinite; }}
            .flicker {{ animation: flicker 0.18s linear infinite; }}
            .blink {{ animation: blink 2.2s linear infinite; }}
            text {{ font-family: "Manrope", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
        </style>
        <linearGradient id="{pfx}-sky" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#010409" />
            <stop offset="24%" stop-color="#030b16" />
            <stop offset="50%" stop-color="#061829" />
            <stop offset="72%" stop-color="#0a2538" />
            <stop offset="88%" stop-color="#113448" />
            <stop offset="100%" stop-color="#1a465c" />
        </linearGradient>
        <linearGradient id="{pfx}-airglow" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="{BLUE}" stop-opacity="0" />
            <stop offset="65%" stop-color="{BLUE}" stop-opacity="0.08" />
            <stop offset="92%" stop-color="#7cc7f7" stop-opacity="0.18" />
            <stop offset="100%" stop-color="#aee2ff" stop-opacity="0.28" />
        </linearGradient>
        <linearGradient id="{pfx}-far-mountains" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#193b4f" stop-opacity="0.72" />
            <stop offset="100%" stop-color="#0d2330" stop-opacity="0.92" />
        </linearGradient>
        <linearGradient id="{pfx}-mid-hills" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#14323b" stop-opacity="0.88" />
            <stop offset="100%" stop-color="#081a1c" stop-opacity="0.98" />
        </linearGradient>
        <linearGradient id="{pfx}-hostile-hills" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#2c1d1f" stop-opacity="0.82" />
            <stop offset="100%" stop-color="#140c0d" stop-opacity="0.98" />
        </linearGradient>
        <linearGradient id="{pfx}-hostile-ground" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#2e1b1b" />
            <stop offset="35%" stop-color="#1a0f0f" />
            <stop offset="100%" stop-color="#080505" />
        </linearGradient>
        <linearGradient id="{pfx}-home-ground" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#143832" />
            <stop offset="35%" stop-color="#0a201d" />
            <stop offset="100%" stop-color="#030b0a" />
        </linearGradient>
        <linearGradient id="{pfx}-cone" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="{GOLD}" stop-opacity="0.42" />
            <stop offset="50%" stop-color="{GOLD}" stop-opacity="0.11" />
            <stop offset="100%" stop-color="{GOLD}" stop-opacity="0.02" />
        </linearGradient>
        <linearGradient id="{pfx}-dome" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="{BLUE}" stop-opacity="0.15" />
            <stop offset="65%" stop-color="{BLUE}" stop-opacity="0.05" />
            <stop offset="100%" stop-color="{BLUE}" stop-opacity="0.01" />
        </linearGradient>
        <linearGradient id="{pfx}-panel" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#3c73bd" />
            <stop offset="45%" stop-color="#1c4278" />
            <stop offset="100%" stop-color="#0b1d3b" />
        </linearGradient>
        <linearGradient id="{pfx}-foil" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#ffe599" />
            <stop offset="38%" stop-color="#eab348" />
            <stop offset="75%" stop-color="#a87018" />
            <stop offset="100%" stop-color="#5c3807" />
        </linearGradient>
        <linearGradient id="{pfx}-concrete" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#b5c9cf" />
            <stop offset="45%" stop-color="#768f96" />
            <stop offset="100%" stop-color="#3b4f56" />
        </linearGradient>
        <linearGradient id="{pfx}-concrete-dark" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#5d757d" />
            <stop offset="100%" stop-color="#26353a" />
        </linearGradient>
        <linearGradient id="{pfx}-olive" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#728562" />
            <stop offset="50%" stop-color="#4e5c42" />
            <stop offset="100%" stop-color="#273021" />
        </linearGradient>
        <linearGradient id="{pfx}-hostile-metal" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#7d6c5c" />
            <stop offset="50%" stop-color="#54473c" />
            <stop offset="100%" stop-color="#2b231d" />
        </linearGradient>
        <linearGradient id="{pfx}-missile-body" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#fff5ed" />
            <stop offset="50%" stop-color="#dec7b6" />
            <stop offset="100%" stop-color="#8c6f5a" />
        </linearGradient>
        <linearGradient id="{pfx}-int-body" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#ffffff" />
            <stop offset="55%" stop-color="#cbe7fc" />
            <stop offset="100%" stop-color="#5a92bd" />
        </linearGradient>
        <linearGradient id="{pfx}-building-lit" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#264e5c" />
            <stop offset="55%" stop-color="#15313b" />
            <stop offset="100%" stop-color="#0a1b22" />
        </linearGradient>
        <linearGradient id="{pfx}-hud-bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#092233" stop-opacity="0.96" />
            <stop offset="100%" stop-color="#030f18" stop-opacity="0.98" />
        </linearGradient>
        <radialGradient id="{pfx}-ewr-beam" cx="{ewr_x - 18}" cy="{GROUND_Y - 44}" r="600" gradientUnits="userSpaceOnUse">
            <stop offset="0%" stop-color="{BLUE}" stop-opacity="0.46" />
            <stop offset="55%" stop-color="{BLUE}" stop-opacity="0.12" />
            <stop offset="100%" stop-color="{BLUE}" stop-opacity="0" />
        </radialGradient>
        <radialGradient id="{pfx}-xband-beam" cx="{xband_x - 4}" cy="{GROUND_Y - 30}" r="320" gradientUnits="userSpaceOnUse">
            <stop offset="0%" stop-color="#9fe0ff" stop-opacity="0.48" />
            <stop offset="100%" stop-color="#9fe0ff" stop-opacity="0" />
        </radialGradient>
        <radialGradient id="{pfx}-launch-glow" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stop-color="#ffcf70" stop-opacity="0.95" />
            <stop offset="100%" stop-color="#ff6a4d" stop-opacity="0" />
        </radialGradient>
        <filter id="{pfx}-glow" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="3" result="blur" />
            <feMerge>
                <feMergeNode in="blur" />
                <feMergeNode in="SourceGraphic" />
            </feMerge>
        </filter>
    </defs>"""

    body: list[str] = []

    # 1. Sky, airglow and starfield
    body.append(f'<rect width="{W}" height="{H}" fill="url(#{pfx}-sky)" />')
    body.append(f'<rect x="0" y="{KARMAN_Y}" width="{W}" height="{GROUND_Y - KARMAN_Y}" fill="url(#{pfx}-airglow)" />')

    # Subtle orbital grid / Earth curvature horizon arc in upper atmosphere
    body.append(
        f'<path d="M-80,{KARMAN_Y + 35} Q{W / 2},{KARMAN_Y - 32} {W + 80},{KARMAN_Y + 35}" '
        f'fill="none" stroke="#6BA4D9" stroke-width="0.9" opacity="0.22" />'
    )

    faint = []
    for _ in range(110):
        fx, fy = rng.uniform(8, W - 8), rng.uniform(8, KARMAN_Y + 20)
        faint.append(f'<circle cx="{n(fx)}" cy="{n(fy)}" r="{n(rng.uniform(0.5, 1.0))}" />')
    body.append('<g fill="#ffffff" opacity="0.55">\n' + "\n".join(faint) + "\n</g>")
    bright = []
    for _ in range(22):
        bx, by = rng.uniform(20, W - 20), rng.uniform(14, KARMAN_Y)
        col = rng.choice(["#ffffff", "#aed8f2", "#ffe8b8"])
        bright.append(f'<circle class="twinkle" cx="{n(bx)}" cy="{n(by)}" r="{n(rng.uniform(1.1, 1.8))}" fill="{col}" />')
    body.append("<g>\n" + "\n".join(bright) + "\n</g>")

    # 1b. Distant Atmospheric Mountain Ranges (Aerial Perspective Depth Layers)
    body.append(f"""<!-- Aerial Perspective Distant Mountain Ridges & Stratospheric Cloud Bands -->
    <g>
        <!-- High-altitude thin stratospheric cirrus bands -->
        <path d="M55,296 Q140,291 235,296 T410,294" fill="none" stroke="#78b8e0" stroke-width="1.2" opacity="0.12" />
        <path d="M620,265 Q740,260 860,265 T1060,263" fill="none" stroke="#78b8e0" stroke-width="1.4" opacity="0.11" />
        <!-- Far pale blue mountain range across the horizon (aerial perspective) -->
        <path d="M0,{GROUND_Y} L0,386 L42,374 L95,385 L148,368 L210,382 L265,371 L330,388 L395,372 L462,384 L535,363 L605,379 L678,361 L745,377 L818,366 L895,381 L952,370 L1035,383 L1108,369 L{W},380 L{W},{GROUND_Y} Z" fill="url(#{pfx}-far-mountains)" />
        <!-- Ridge crest highlight on far mountains -->
        <path d="M0,386 L42,374 L95,385 L148,368 L210,382 L265,371 L330,388 L395,372 L462,384 L535,363 L605,379 L678,361 L745,377 L818,366 L895,381 L952,370 L1035,383 L1108,369 L{W},380" fill="none" stroke="#6aa6cc" stroke-width="0.7" opacity="0.32" />
        <!-- Mid-distance hostile hills (left of border) -->
        <path d="M0,{GROUND_Y} L0,393 L58,382 L122,394 L176,381 L244,392 L292,385 L{border_x},397 L{border_x},{GROUND_Y} Z" fill="url(#{pfx}-hostile-hills)" />
        <!-- Mid-distance Waikiki coastal/piedmont hills (right of border) -->
        <path d="M{border_x},{GROUND_Y} L{border_x},397 L382,385 L452,394 L518,383 L592,393 L668,380 L738,392 L812,383 L885,394 L948,385 L1028,393 L1085,384 L{W},392 L{W},{GROUND_Y} Z" fill="url(#{pfx}-mid-hills)" />
    </g>""")

    # 2. Altitude reference lines
    body.append(f"""<!-- Altitude Reference Lines -->
    <g font-size="9.5" font-weight="700" letter-spacing="1.2">
        <line x1="0" y1="{KARMAN_Y}" x2="{W}" y2="{KARMAN_Y}" stroke="{BLUE}" stroke-width="1" stroke-dasharray="3 7" opacity="0.5" />
        <text x="22" y="{KARMAN_Y - 7}" fill="{BLUE}" opacity="0.9">{karman}</text>
        <line x1="0" y1="{ENDO_Y}" x2="{W}" y2="{ENDO_Y}" stroke="{BLUE}" stroke-width="1" stroke-dasharray="3 7" opacity="0.32" />
        <text x="22" y="{ENDO_Y - 7}" fill="{BLUE}" opacity="0.8">{endo}</text>
    </g>""")

    # 3. Tier labels (right side, one per altitude band)
    tier_y = [104, KARMAN_Y + 30, ENDO_Y + 30]
    tier_els = []
    for (title, sub, col), ty in zip(tiers, tier_y):
        tier_els.append(f"""<g transform="translate(1136, {ty})">
            <rect x="-4" y="-10" width="4" height="26" rx="2" fill="{col}" />
            <text x="-12" y="0" fill="#fbf7f0" font-size="11" font-weight="800" letter-spacing="1.2" text-anchor="end">{title}</text>
            <text x="-12" y="14" fill="{col}" font-size="9.5" font-weight="700" letter-spacing="1" text-anchor="end">{sub}</text>
        </g>""")
    body.append("<!-- Engagement Tier Labels -->\n<g>\n" + "\n".join(tier_els) + "\n</g>")

    # 4. Transborder defense umbrella (extends past the border to cover allied airspace)
    dome_id = f"{pfx}-dome-arc"
    dome_d = f"M215,{GROUND_Y} A575,300 0 0 1 1365,{GROUND_Y}"
    body.append(f"""<!-- Transborder Defense Umbrella -->
    <path d="{dome_d} Z" fill="url(#{pfx}-dome)" />
    <path id="{dome_id}" d="{dome_d}" fill="none" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="10 8" opacity="0.65" class="dash-slow" />
    <path d="{dome_d}" fill="none" stroke="{BLUE}" stroke-width="7" opacity="0.08" />
    <text font-size="10" font-weight="800" letter-spacing="2.2" fill="{BLUE}" dy="-6">
        <textPath href="#{dome_id}" startOffset="8%">{dome_text}</textPath>
    </text>""")

    # 5. Satellite IR sensor cone over the launch area and orbital crosslinks
    body.append(f"""<!-- Space-Based Infrared Sensor Coverage -->
    <polygon points="{sat1[0] - 6},{sat1[1] + 15} {sat1[0] + 6},{sat1[1] + 15} 312,{GROUND_Y} 30,{GROUND_Y}" fill="url(#{pfx}-cone)" class="cone" />
    <polygon points="{sat2[0] - 5},{sat2[1] + 15} {sat2[0] + 5},{sat2[1] + 15} 700,{KARMAN_Y + 20} 590,{KARMAN_Y + 8}" fill="url(#{pfx}-cone)" opacity="0.7" class="cone" />
    <path d="M{sat1[0] + 34},{sat1[1] - 2} Q{(sat1[0] + sat2[0]) // 2},{sat1[1] - 34} {sat2[0] - 34},{sat2[1] - 2}" fill="none" stroke="{GOLD}" stroke-width="1.2" stroke-dasharray="4 6" opacity="0.6" class="dash" />""")

    def satellite(cx: float, cy: float, flip: bool = False) -> str:
        s = "-" if flip else ""
        return f"""<g transform="translate({cx}, {cy})">
        <!-- Solar array support boom & articulating truss -->
        <line x1="-54" y1="0" x2="54" y2="0" stroke="#b0bec5" stroke-width="1.6" />
        <polygon points="-18,-3 -12,0 -18,3" fill="#78909c" />
        <polygon points="18,-3 12,0 18,3" fill="#78909c" />
        <!-- Left & Right Deployed Multi-Panel GaAs Solar Arrays -->
        <rect x="-54" y="-8" width="36" height="16" rx="1.2" fill="url(#{pfx}-panel)" stroke="#7cc4f5" stroke-width="0.9" />
        <rect x="18" y="-8" width="36" height="16" rx="1.2" fill="url(#{pfx}-panel)" stroke="#7cc4f5" stroke-width="0.9" />
        <!-- Photovoltaic cell matrix grid -->
        <path d="M-45,-8 V8 M-36,-8 V8 M-27,-8 V8 M27,-8 V8 M36,-8 V8 M45,-8 V8 M-54,-2.5 H-18 M-54,2.5 H-18 M18,-2.5 H54 M18,2.5 H54" stroke="#64a6de" stroke-width="0.55" opacity="0.8" />
        <!-- Spacecraft hexagonal bus wrapped in gold MLI thermal blanket -->
        <rect x="-12" y="-11" width="24" height="21" rx="2.2" fill="url(#{pfx}-foil)" stroke="#5a3a0a" stroke-width="0.9" />
        <polygon points="-12,-11 -5,-14 5,-14 12,-11" fill="#cfa03c" stroke="#5a3a0a" stroke-width="0.7" />
        <!-- MLI thermal blanket seams & sun-shield louvers -->
        <path d="M-12,-4 H12 M-12,3 H12 M-4,-11 V10 M4,-11 V10" stroke="#7a4f12" stroke-width="0.6" opacity="0.75" />
        <!-- Cryogenic Schmidt-Cassegrain IR Telescope Payload Barrel & Sunshield Baffle -->
        <rect x="-6" y="10" width="12" height="6" fill="#cfd8dc" stroke="#37474f" stroke-width="0.8" />
        <polygon points="-7,16 7,16 5,20 -5,20" fill="#90a4ae" stroke="#263238" stroke-width="0.7" />
        <ellipse cx="0" cy="20" rx="5" ry="1.8" fill="#071326" stroke="{GOLD}" stroke-width="0.8" />
        <ellipse cx="-1.2" cy="20" rx="2" ry="0.7" fill="#38bdf8" opacity="0.75" />
        <!-- Ka-Band Crosslink High-Gain Parabolic Dish & Feed Horn -->
        <path d="M{s}8,-12 L{s}15,-20" stroke="#cfd8dc" stroke-width="1.2" />
        <path d="M{s}11,-23 Q{s}18,-24 {s}20,-17" fill="none" stroke="#e2f1fc" stroke-width="1.8" />
        <line x1="{s}15" y1="-20" x2="{s}18" y2="-22" stroke="{GOLD}" stroke-width="0.9" />
        <!-- Telemetry status beacon -->
        <circle cx="0" cy="-1" r="2.2" fill="{GREEN}" class="blink" />
    </g>"""

    body.append("<!-- IR Early Warning Satellites -->")
    body.append(satellite(*sat1))
    body.append(satellite(*sat2, flip=True))
    body.append(f'<text x="{sat1[0] + 62}" y="{sat1[1] + 4}" fill="{GOLD}" font-size="9" font-weight="700" letter-spacing="1.1">{sat_label}</text>')

    # 6. Radar beams (behind ground assets)
    ewr_origin = (ewr_x - 18, GROUND_Y - 44)
    xband_origin = (xband_x - 4, GROUND_Y - 30)
    body.append(f"""<!-- Early Warning Radar Sweep -->
    <g>
        <path d="{wedge(ewr_origin[0], ewr_origin[1], 600, -172, -150)}" fill="url(#{pfx}-ewr-beam)" />
        <animateTransform attributeName="transform" type="rotate" values="0 {n(ewr_origin[0])} {n(ewr_origin[1])}; 32 {n(ewr_origin[0])} {n(ewr_origin[1])}; 0 {n(ewr_origin[0])} {n(ewr_origin[1])}" dur="9s" repeatCount="indefinite" />
    </g>
    <!-- Forward X-Band Radar Beam -->
    <g>
        <path d="{wedge(xband_origin[0], xband_origin[1], 320, -128, -116)}" fill="url(#{pfx}-xband-beam)" />
        <animateTransform attributeName="transform" type="rotate" values="0 {n(xband_origin[0])} {n(xband_origin[1])}; -22 {n(xband_origin[0])} {n(xband_origin[1])}; 0 {n(xband_origin[0])} {n(xband_origin[1])}" dur="5s" repeatCount="indefinite" />
    </g>""")

    # 7. Predicted (averted) threat trajectories
    body.append(f"""<!-- Predicted Threat Trajectories -->
    <g fill="none" stroke="{THREAT_SOFT}" stroke-width="1.1" stroke-dasharray="2 6" opacity="0.45">
        <path d="{quad_d(icbm_p0, icbm_p1, icbm_p2)}" />
        <path d="{quad_d(srbm_p0, srbm_p1, srbm_p2)}" />
        <path d="M{n(cruise_hit[0])},{n(cruise_hit[1])} C560,358 680,372 {c2_x - 10},388" />
    </g>
    <g transform="translate({icbm_p2[0]}, {icbm_p2[1]})" fill="none" stroke="{THREAT_SOFT}" stroke-width="1.2" opacity="0.8">
        <circle r="9" />
        <path d="M-14,0 H-5 M5,0 H14 M0,-14 V-5 M0,5 V14" />
        <circle r="9" class="pulse" />
    </g>""")

    # 8. Ground: hostile side and Waikiki territory with geological strata & natural vegetation clusters
    body.append(f"""<!-- Foreground Terrain, Sub-Surface Rock Strata & Natural Vegetation Clusters -->
    <path d="M0,{GROUND_Y + 2} C60,{GROUND_Y - 6} 140,{GROUND_Y - 2} 210,{GROUND_Y - 5} C260,{GROUND_Y - 7} 300,{GROUND_Y - 1} {border_x},{GROUND_Y} L{border_x},{H} L0,{H} Z" fill="url(#{pfx}-hostile-ground)" />
    <path d="M{border_x},{GROUND_Y} C420,{GROUND_Y - 4} 560,{GROUND_Y + 2} 700,{GROUND_Y - 2} C840,{GROUND_Y - 5} 960,{GROUND_Y + 1} {W},{GROUND_Y - 3} L{W},{H} L{border_x},{H} Z" fill="url(#{pfx}-home-ground)" />
    <!-- Geological sub-surface rock strata lines -->
    <path d="M0,{GROUND_Y + 14} C80,{GROUND_Y + 8} 180,{GROUND_Y + 15} {border_x},{GROUND_Y + 12}" fill="none" stroke="#472a2a" stroke-width="1" opacity="0.45" />
    <path d="M0,{GROUND_Y + 28} C110,{GROUND_Y + 22} 220,{GROUND_Y + 29} {border_x},{GROUND_Y + 26}" fill="none" stroke="#361f1f" stroke-width="1.2" opacity="0.35" />
    <path d="M{border_x},{GROUND_Y + 12} C470,{GROUND_Y + 9} 640,{GROUND_Y + 16} 820,{GROUND_Y + 10} C960,{GROUND_Y + 14} 1060,{GROUND_Y + 9} {W},{GROUND_Y + 11}" fill="none" stroke="#1e5248" stroke-width="1" opacity="0.45" />
    <path d="M{border_x},{GROUND_Y + 26} C510,{GROUND_Y + 22} 710,{GROUND_Y + 29} 910,{GROUND_Y + 24} C1020,{GROUND_Y + 27} 1100,{GROUND_Y + 23} {W},{GROUND_Y + 25}" fill="none" stroke="#143b34" stroke-width="1.2" opacity="0.35" />
    <!-- Natural irregular vegetation canopy clusters along terrain horizon -->
    <g fill="#1b4d44" opacity="0.75">
        <path d="M352,{GROUND_Y - 1} Q355,{GROUND_Y - 6} 359,{GROUND_Y - 3} Q363,{GROUND_Y - 8} 368,{GROUND_Y - 3} Q372,{GROUND_Y - 6} 375,{GROUND_Y - 1} Z" />
        <path d="M454,{GROUND_Y - 1} Q458,{GROUND_Y - 7} 463,{GROUND_Y - 3} Q467,{GROUND_Y - 8} 472,{GROUND_Y - 2} Q476,{GROUND_Y - 6} 479,{GROUND_Y - 1} Z" />
        <path d="M562,{GROUND_Y} Q566,{GROUND_Y - 6} 571,{GROUND_Y - 2} Q576,{GROUND_Y - 7} 581,{GROUND_Y} Z" />
        <path d="M684,{GROUND_Y - 1} Q688,{GROUND_Y - 7} 693,{GROUND_Y - 3} Q698,{GROUND_Y - 9} 703,{GROUND_Y - 3} Q707,{GROUND_Y - 6} 711,{GROUND_Y - 1} Z" />
        <path d="M812,{GROUND_Y - 3} Q816,{GROUND_Y - 8} 821,{GROUND_Y - 4} Q825,{GROUND_Y - 9} 830,{GROUND_Y - 3} Z" />
        <path d="M926,{GROUND_Y - 1} Q930,{GROUND_Y - 7} 935,{GROUND_Y - 3} Q939,{GROUND_Y - 8} 943,{GROUND_Y - 1} Z" />
    </g>
    <!-- Illuminated terrain horizon rim -->
    <path d="M0,{GROUND_Y + 2} C60,{GROUND_Y - 6} 140,{GROUND_Y - 2} 210,{GROUND_Y - 5} C260,{GROUND_Y - 7} 300,{GROUND_Y - 1} {border_x},{GROUND_Y}" fill="none" stroke="#8c4f46" stroke-width="1.3" opacity="0.6" />
    <path d="M{border_x},{GROUND_Y} C420,{GROUND_Y - 4} 560,{GROUND_Y + 2} 700,{GROUND_Y - 2} C840,{GROUND_Y - 5} 960,{GROUND_Y + 1} {W},{GROUND_Y - 3}" fill="none" stroke="#629e93" stroke-width="1.4" opacity="0.65" />
    <!-- Demarcation Border Zone (Fence, Guard Tower & Striped Marker Pillar) -->
    <g>
        <line x1="{border_x}" y1="295" x2="{border_x}" y2="{GROUND_Y + 34}" stroke="{THREAT_SOFT}" stroke-width="1.4" stroke-dasharray="6 5" opacity="0.85" />
        <!-- Border security watchtower silhouette -->
        <path d="M{border_x - 14},{GROUND_Y} L{border_x - 11},{GROUND_Y - 18} H{border_x - 7} L{border_x - 4},{GROUND_Y}" fill="none" stroke="#8c584c" stroke-width="0.9" opacity="0.75" />
        <rect x="{border_x - 13}" y="{GROUND_Y - 23}" width="8" height="5" fill="#3d2420" stroke="#a6685b" stroke-width="0.7" />
        <!-- Striped border marker post -->
        <rect x="{border_x - 3}" y="{GROUND_Y - 15}" width="6" height="15" rx="0.8" fill="#e8e1d6" stroke="#1a0f0f" stroke-width="0.5" />
        <rect x="{border_x - 3}" y="{GROUND_Y - 15}" width="6" height="4" fill="{THREAT_SOFT}" />
        <rect x="{border_x - 3}" y="{GROUND_Y - 7}" width="6" height="3.5" fill="{THREAT_SOFT}" />
    </g>""")

    # Helper for realistic heavy military wheels with alloy hubs
    def wheel_row(xs: list[float], wy: float, r: float) -> str:
        els = []
        for wx in xs:
            els.append(
                f'<circle cx="{n(wx)}" cy="{n(wy)}" r="{n(r)}" fill="#121414" stroke="#333836" stroke-width="0.8" />'
                f'<circle cx="{n(wx)}" cy="{n(wy)}" r="{n(r * 0.48)}" fill="#4d5753" />'
            )
        return "".join(els)

    # 9. Hostile launchers (Realistic 10x10 / 8x8 TEL Vehicles with Stabilizer Jacks & Erector Cylinders)
    body.append(f"""<!-- Hostile Road-Mobile ICBM TEL Launcher (8-Axle Heavy Transporter Erector Launcher) -->
    <g transform="translate({icbm_tel_x}, {GROUND_Y - 4})">
        <!-- Ground shadow & deployed hydraulic outrigger stabilizer jacks -->
        <ellipse cx="2" cy="1" rx="38" ry="2.2" fill="#000000" opacity="0.65" />
        <path d="M-28,-5 V0 H-32 M8,-5 V0 H12" stroke="#5a4c40" stroke-width="1.3" fill="none" />
        <!-- Heavy articulated 8-axle chassis frame -->
        <rect x="-32" y="-11" width="58" height="6.5" rx="1.2" fill="url(#{pfx}-hostile-metal)" stroke="#1d1712" stroke-width="0.8" />
        <!-- Engine generator bay behind cab -->
        <rect x="14" y="-17" width="10" height="6" fill="#463b32" stroke="#1d1712" stroke-width="0.7" />
        <line x1="16" y1="-15" x2="22" y2="-15" stroke="#1d1712" stroke-width="0.7" />
        <!-- Armored forward control cab & windshield -->
        <polygon points="24,-11 24,-20 35,-20 38,-14 38,-11" fill="url(#{pfx}-hostile-metal)" stroke="#1d1712" stroke-width="0.8" />
        <polygon points="28,-18.5 34,-18.5 36.5,-14.5 28,-14.5" fill="#9fb4ba" opacity="0.8" />
        <!-- Twin hydraulic erector pistons & truss cradle -->
        <line x1="-18" y1="-11" x2="-6" y2="-28" stroke="#9e8c7a" stroke-width="2" />
        <line x1="-14" y1="-11" x2="-5" y2="-23" stroke="#5c4e41" stroke-width="1.2" />
        <!-- Vertical ribbed ICBM launch canister tube (erected) -->
        <rect x="-6.5" y="-44" width="12" height="33" rx="1.5" fill="url(#{pfx}-hostile-metal)" stroke="#1d1712" stroke-width="0.9" />
        <path d="M-6.5,-38 H5.5 M-6.5,-31 H5.5 M-6.5,-24 H5.5 M-6.5,-17 H5.5" stroke="#2b231d" stroke-width="0.9" />
        <!-- Open blow-out canister cap -->
        <path d="M-6.5,-44 L-11,-48 M5.5,-44 L10,-48" stroke="#6b5c4e" stroke-width="1.2" />
        {wheel_row([-25, -16, -7, 4, 15, 29], -2.8, 3.9)}
    </g>
    <!-- Hostile Short-Range Ballistic Missile TEL Launcher -->
    <g transform="translate({srbm_tel_x}, {GROUND_Y - 5})">
        <ellipse cx="2" cy="1" rx="28" ry="2" fill="#000000" opacity="0.65" />
        <!-- Outrigger jacks -->
        <path d="M-21,-4 V0 H-24 M12,-4 V0 H15" stroke="#5a4c40" stroke-width="1.2" fill="none" />
        <!-- 8x8 Tactical chassis -->
        <rect x="-24" y="-10" width="43" height="6" rx="1.2" fill="url(#{pfx}-hostile-metal)" stroke="#1d1712" stroke-width="0.8" />
        <!-- Armored cab -->
        <polygon points="18,-10 18,-18 27,-18 30,-13 30,-10" fill="url(#{pfx}-hostile-metal)" stroke="#1d1712" stroke-width="0.8" />
        <polygon points="21,-16.5 26,-16.5 28,-13 21,-13" fill="#9fb4ba" opacity="0.8" />
        <!-- Angled SRBM erector launcher box & hydraulic ram -->
        <line x1="-12" y1="-10" x2="-4" y2="-21" stroke="#9e8c7a" stroke-width="1.6" />
        <g transform="translate(-16, -11) rotate(-55)">
            <rect x="0" y="-4.5" width="22" height="9" rx="1.2" fill="url(#{pfx}-hostile-metal)" stroke="#1d1712" stroke-width="0.8" />
            <line x1="6" y1="-4.5" x2="6" y2="4.5" stroke="#2b231d" stroke-width="0.8" />
            <line x1="14" y1="-4.5" x2="14" y2="4.5" stroke="#2b231d" stroke-width="0.8" />
        </g>
        {wheel_row([-17, -7, 7, 19], -2, 3.5)}
    </g>""")

    # Launch flashes synced with each engagement
    def launch_flash(x: float, y: float, begin: float) -> str:
        common = f'dur="{CYCLE}s" begin="{n(begin)}s" repeatCount="indefinite"'
        return f"""<circle cx="{n(x)}" cy="{n(y)}" r="16" fill="url(#{pfx}-launch-glow)" opacity="0">
        <animate attributeName="opacity" values="0;1;0;0" keyTimes="0;0.01;0.08;1" {common} />
        <animate attributeName="r" values="6;18;26;26" keyTimes="0;0.02;0.08;1" {common} />
    </circle>"""

    body.append("<!-- Launch Flashes -->")
    body.append(launch_flash(icbm_p0[0], icbm_p0[1], 0))
    body.append(launch_flash(srbm_p0[0], srbm_p0[1], 4))

    # 10. Waikiki defensive assets (Detailed X-Band AESA Radar, Point Defense, Terminal THAAD Battery, C2 Bunker, Silos, City, EWR)
    body.append(f"""<!-- Forward-Based Mobile X-Band AESA Radar (AN/TPY-2 Style) -->
    <g transform="translate({xband_x}, {GROUND_Y - 3})">
        <ellipse cx="0" cy="1" rx="30" ry="2" fill="#000000" opacity="0.6" />
        <!-- Outrigger leveling jacks -->
        <path d="M-24,-4 V0 H-28 M20,-4 V0 H24" stroke="#5f6f52" stroke-width="1.3" fill="none" />
        <!-- Heavy trailer chassis & cooling/power unit module -->
        <rect x="-26" y="-10" width="50" height="6.5" rx="1.5" fill="url(#{pfx}-olive)" stroke="#182114" stroke-width="0.8" />
        <rect x="8" y="-17" width="14" height="7" rx="1" fill="#3f4d36" stroke="#182114" stroke-width="0.8" />
        <path d="M10,-15 H20 M10,-13 H20" stroke="#1c2418" stroke-width="0.7" />
        <!-- Rotating Azimuth Pedestal & Hydraulic Elevation Cylinders -->
        <polygon points="-14,-10 -10,-16 -2,-16 2,-10" fill="#46543c" stroke="#182114" stroke-width="0.8" />
        <line x1="-12" y1="-14" x2="-15" y2="-24" stroke="#9fb4ba" stroke-width="1.6" />
        <line x1="0" y1="-14" x2="4" y2="-20" stroke="#5f6f52" stroke-width="1.8" />
        <!-- Tilted High-Resolution X-Band Phased-Array Antenna Face -->
        <g transform="translate(-5, -23) rotate(-35)">
            <rect x="-16" y="-4" width="32" height="23" rx="1.5" fill="#1b2e3b" stroke="#9fe0ff" stroke-width="1.1" />
            <rect x="-14" y="-2" width="28" height="19" fill="url(#{pfx}-aesa-grid)" />
            <!-- Active T/R module specular highlight bar -->
            <line x1="-13" y1="-1" x2="13" y2="-1" stroke="#e0f6ff" stroke-width="0.9" opacity="0.85" />
            <!-- Rear cooling manifold spine -->
            <rect x="-10" y="19" width="20" height="3" fill="#34422d" stroke="#182114" stroke-width="0.7" />
        </g>
        {wheel_row([-18, -8, 10, 19], -2, 3.5)}
    </g>
    <!-- Lower Tier Point Defense SAM/C-RAM Mobile Launcher -->
    <g transform="translate({point_x}, {GROUND_Y - 3})">
        <ellipse cx="1" cy="1" rx="28" ry="2" fill="#000000" opacity="0.6" />
        <path d="M-21,-4 V0 H-24 M10,-4 V0 H13" stroke="#5f6f52" stroke-width="1.2" fill="none" />
        <!-- 6x6 Armored tactical truck chassis & cab -->
        <rect x="-24" y="-10" width="48" height="6.5" rx="1.5" fill="url(#{pfx}-olive)" stroke="#182114" stroke-width="0.8" />
        <polygon points="14,-10 14,-19 23,-19 26,-14 26,-10" fill="url(#{pfx}-olive)" stroke="#182114" stroke-width="0.8" />
        <polygon points="17,-17.5 22,-17.5 24,-14 17,-14" fill="#9fb4ba" opacity="0.8" />
        <!-- Turret pedestal & integrated fire-control tracking radar dish -->
        <polygon points="-10,-10 -7,-15 5,-15 8,-10" fill="#3f4d36" stroke="#182114" stroke-width="0.8" />
        <ellipse cx="-8" cy="-18" rx="2.2" ry="4" fill="#7c9c87" stroke="#182114" stroke-width="0.7" />
        <!-- Quad Point-Defense Interceptor Canister Pod -->
        <g transform="translate(8, -12) rotate({point_angle})">
            <rect x="0" y="-6" width="{point_len}" height="12" rx="1.2" fill="url(#{pfx}-olive)" stroke="#182114" stroke-width="0.8" />
            <path d="M0,-2 H{point_len} M0,2 H{point_len} M7,-6 V6 M16,-6 V6" stroke="#1c2418" stroke-width="0.7" />
            <circle cx="{point_len}" cy="-3.5" r="1.4" fill="{GREEN}" />
            <circle cx="{point_len}" cy="0" r="1.4" fill="{GREEN}" />
            <circle cx="{point_len}" cy="3.5" r="1.4" fill="{GREEN}" />
        </g>
        {wheel_row([-16, -4, 15], -2, 3.5)}
    </g>
    <!-- Middle Tier Terminal High-Altitude Interceptor Battery (THAAD / Arrow-3 Style) -->
    <g transform="translate({terminal_x}, {GROUND_Y - 3})">
        <ellipse cx="2" cy="1" rx="36" ry="2.2" fill="#000000" opacity="0.65" />
        <path d="M-27,-4 V0 H-31 M16,-4 V0 H20" stroke="#5f6f52" stroke-width="1.4" fill="none" />
        <!-- Heavy 8x8 HEMTT Tactical Chassis & Armored Cab -->
        <rect x="-30" y="-11" width="62" height="7.5" rx="1.5" fill="url(#{pfx}-olive)" stroke="#182114" stroke-width="0.8" />
        <rect x="11" y="-18" width="9" height="7" fill="#3f4d36" stroke="#182114" stroke-width="0.7" />
        <polygon points="21,-11 21,-22 32,-22 35,-15 35,-11" fill="url(#{pfx}-olive)" stroke="#182114" stroke-width="0.8" />
        <polygon points="25,-20 31,-20 33,-15.5 25,-15.5" fill="#9fb4ba" opacity="0.82" />
        <!-- Dual hydraulic elevation booms -->
        <line x1="-10" y1="-11" x2="2" y2="-26" stroke="#9fb4ba" stroke-width="2" />
        <line x1="-5" y1="-11" x2="5" y2="-21" stroke="#46543c" stroke-width="1.6" />
        <!-- Multi-Round Terminal Interceptor Canister Rack -->
        <g transform="translate(10, -13) rotate({terminal_angle})">
            <rect x="0" y="-8" width="{terminal_len}" height="16" rx="1.4" fill="url(#{pfx}-olive)" stroke="#182114" stroke-width="0.9" />
            <path d="M0,-3 H{terminal_len} M0,3 H{terminal_len} M10,-8 V8 M22,-8 V8" stroke="#1c2418" stroke-width="0.7" />
            <rect x="{terminal_len - 3.5}" y="-8" width="3.5" height="16" rx="0.6" fill="{GOLD}" opacity="0.9" />
        </g>
        {wheel_row([-21, -10, 12, 24], -2, 3.8)}
    </g>
    <!-- Hardened Command, Control, Battle Management and Communications (C2BMC) Center -->
    <g transform="translate({c2_x}, {GROUND_Y})">
        <ellipse cx="0" cy="1" rx="48" ry="2.5" fill="#000000" opacity="0.65" />
        <!-- Reinforced sloped concrete blast bunker with wing bays -->
        <polygon points="-44,0 -34,-20 34,-20 44,0" fill="url(#{pfx}-concrete-dark)" stroke="#1f2e33" stroke-width="1" />
        <polygon points="-36,0 -27,-27 27,-27 36,0" fill="url(#{pfx}-concrete)" stroke="#2c3e44" stroke-width="1" />
        <!-- Bunker roof overhang & structural blast ribs -->
        <line x1="-28" y1="-27" x2="28" y2="-27" stroke="#e2f2f5" stroke-width="1.4" opacity="0.8" />
        <path d="M-18,0 L-14,-27 M18,0 L14,-27" stroke="#3b4f56" stroke-width="1" opacity="0.6" />
        <!-- Armored blast doors & illuminated battle-management ops windows -->
        <rect x="-9" y="-13" width="18" height="13" rx="1" fill="#142024" stroke="#2c3e44" stroke-width="0.9" />
        <line x1="0" y1="-13" x2="0" y2="0" stroke="#3b4f56" stroke-width="0.8" />
        <g fill="#ffcf70" stroke="#2c3e44" stroke-width="0.4">
            <rect x="-26" y="-19" width="6" height="4" rx="0.5" />
            <rect x="-18" y="-19" width="6" height="4" rx="0.5" />
            <rect x="12" y="-19" width="6" height="4" rx="0.5" />
            <rect x="20" y="-19" width="6" height="4" rx="0.5" />
        </g>
        <!-- Geodesic SATCOM Radome with geodesic facet lines -->
        <path d="M-24,-27 A12,12 0 0 1 0,-27 Z" fill="url(#{pfx}-concrete)" stroke="#4f6970" stroke-width="0.9" />
        <path d="M-20,-27 A8,11 0 0 1 -4,-27 M-12,-39 V-27 M-22,-32 H-2" fill="none" stroke="#ffffff" stroke-width="0.5" opacity="0.55" />
        <!-- Secondary microwave dish on left roof -->
        <path d="M-27,-27 V-33 M-30,-35 Q-26,-33 -25,-30" fill="none" stroke="#b0bec5" stroke-width="1.1" />
        <!-- Lattice communications & data-link mast -->
        <polygon points="15,-27 18,-52 21,-27" fill="none" stroke="#b0bec5" stroke-width="1.1" />
        <path d="M10,-44 H26 M12,-38 H24 M14,-32 H22" stroke="#b0bec5" stroke-width="1.1" />
        <circle cx="18" cy="-53" r="2" fill="{THREAT}" class="blink" />
        <circle cx="-12" cy="-36" r="4" fill="none" stroke="{GOLD}" stroke-width="1.4" class="pulse" />
    </g>
    <!-- Underground Midcourse Exo-Atmospheric Interceptor Silo Field (GBI Complex) -->
    <g transform="translate({silo_x}, {GROUND_Y})">
        <!-- Reinforced concrete silo apron pad with yellow/black hazard markings -->
        <polygon points="-48,0 -43,-5 43,-5 48,0" fill="url(#{pfx}-concrete)" stroke="#22343a" stroke-width="0.9" />
        <line x1="-42" y1="-4.5" x2="42" y2="-4.5" stroke="#d5ede9" stroke-width="0.7" opacity="0.6" />
        <!-- Three underground launch tube collars -->
        <g fill="#081012" stroke="#9fb4ba" stroke-width="0.9">
            <ellipse cx="-26" cy="-3" rx="8.5" ry="2.6" />
            <ellipse cx="0" cy="-3" rx="8.5" ry="2.6" />
            <ellipse cx="26" cy="-3" rx="8.5" ry="2.6" />
        </g>
        <!-- Warm launch glow inside active center silo tube -->
        <ellipse cx="0" cy="-3" rx="5.5" ry="1.6" fill="{INTERCEPTOR}" opacity="0.65" />
        <!-- Heavy hydraulic clamshell blast doors (outer silos closed/cracked, center silo open vertical) -->
        <g fill="url(#{pfx}-concrete-dark)" stroke="#1c2b30" stroke-width="0.8">
            <polygon points="-37,-4 -27,-9 -25,-6 -35,-2" />
            <rect x="8.5" y="-16" width="3.2" height="13" rx="0.8" />
            <polygon points="37,-4 27,-9 25,-6 35,-2" />
        </g>
        <!-- Lightning arrestor towers & perimeter security sensors -->
        <line x1="-41" y1="-5" x2="-41" y2="-16" stroke="#7f959b" stroke-width="0.9" />
        <line x1="41" y1="-5" x2="41" y2="-16" stroke="#7f959b" stroke-width="0.9" />
        <circle cx="-41" cy="-16.5" r="1" fill="{GREEN}" />
        <circle cx="41" cy="-16.5" r="1" fill="{GREEN}" />
    </g>""")

    # Protected city skyline (Multi-tiered modern architecture with setbacks, spires, helipad & curtain-wall glazing)
    buildings = [
        (-50, 15, 28, "flat"),
        (-33, 15, 48, "spire"),
        (-15, 18, 66, "crown"),
        (5, 13, 42, "flat"),
        (20, 17, 56, "sloped"),
        (39, 14, 34, "flat"),
    ]
    bld = []
    windows = []
    for bx, bw, bh, style in buildings:
        # Main tower volume with 3D side shadow strip
        bld.append(
            f'<rect x="{bx}" y="{-bh}" width="{bw}" height="{bh}" fill="url(#{pfx}-building-lit)" stroke="#356878" stroke-width="0.8" />'
            f'<rect x="{bx + bw - 3.5}" y="{-bh}" width="3.5" height="{bh}" fill="#071318" opacity="0.55" />'
        )
        if style == "crown":
            bld.append(
                f'<rect x="{bx + 3}" y="{-bh - 6}" width="{bw - 6}" height="6" fill="url(#{pfx}-building-lit)" stroke="#48899e" stroke-width="0.7" />'
                f'<line x1="{bx + bw / 2}" y1="{-bh - 6}" x2="{bx + bw / 2}" y2="{-bh - 16}" stroke="#9fb4ba" stroke-width="1.1" />'
                f'<circle cx="{bx + bw / 2}" cy="{-bh - 17}" r="1.6" fill="{THREAT}" class="blink" />'
            )
        elif style == "spire":
            bld.append(
                f'<polygon points="{bx + 2},{-bh} {bx + bw / 2},{-bh - 8} {bx + bw - 2},{-bh}" fill="#224957" stroke="#3d7587" stroke-width="0.7" />'
            )
        elif style == "sloped":
            bld.append(
                f'<polygon points="{bx},{-bh} {bx + bw},{-bh - 6} {bx + bw},{-bh}" fill="#1f4452" stroke="#3d7587" stroke-width="0.7" />'
                f'<line x1="{bx + 2}" y1="{-bh + 2}" x2="{bx + bw - 2}" y2="{-bh + 2}" stroke="#7ce0ff" stroke-width="0.8" opacity="0.7" />'
            )
        for wy in range(-bh + 5, -4, 6):
            for wx in range(bx + 2, bx + bw - 4, 4):
                if rng.random() < 0.62:
                    wcol = "#ffcf70" if rng.random() < 0.78 else "#8CE0FF"
                    windows.append(f'<rect x="{wx}" y="{wy}" width="2.2" height="3.2" fill="{wcol}" />')

    body.append(f"""<!-- Protected City Skyline -->
    <g transform="translate({city_x}, {GROUND_Y})">
        <!-- Ambient city light dome glow -->
        <ellipse cx="0" cy="-18" rx="58" ry="26" fill="#ffcf70" opacity="0.06" />
        {"".join(bld)}
        <g opacity="0.88">{"".join(windows)}</g>
    </g>""")

    # Early warning phased-array radar (PAVE PAWS / BMEWS Dual-Face Solid-State Phased Array Pyramid)
    body.append(f"""<!-- Early Warning Phased-Array Radar (PAVE PAWS Dual-Face Pyramid Facility) -->
    <g transform="translate({ewr_x}, {GROUND_Y})">
        <ellipse cx="2" cy="1" rx="48" ry="2.5" fill="#000000" opacity="0.65" />
        <!-- Concrete foundation plinth -->
        <rect x="-44" y="-5" width="90" height="5" rx="1" fill="#33464d" stroke="#1c2a2e" stroke-width="0.8" />
        <!-- Left (Active West-Facing) Sloped Concrete Pyramid Face -->
        <polygon points="-41,-5 -22,-78 4,-78 2,-5" fill="url(#{pfx}-concrete)" stroke="#2c3e44" stroke-width="1" />
        <!-- Right (Shaded East-Facing) Sloped Concrete Pyramid Face -->
        <polygon points="2,-5 4,-78 27,-78 45,-5" fill="url(#{pfx}-concrete-dark)" stroke="#1f2e33" stroke-width="1" />
        <!-- Structural concrete seam lines & maintenance gallery -->
        <path d="M-32,-38 H36 M-27,-58 H31" stroke="#2c3e44" stroke-width="0.7" opacity="0.55" />
        <line x1="-22" y1="-78" x2="27" y2="-78" stroke="#e8eef0" stroke-width="1.4" />
        <!-- Rooftop lightning arrestor mast & aircraft warning beacon -->
        <line x1="4" y1="-78" x2="4" y2="-90" stroke="#b0bec5" stroke-width="1.2" />
        <circle cx="4" cy="-91" r="1.8" fill="{THREAT}" class="blink" />
        <!-- Primary Active Octagonal UHF AESA Phased-Array Aperture on West Face -->
        <g transform="translate(-17, -42) rotate(13)">
            <polygon points="-7,-18 7,-18 16,-9 16,9 7,18 -7,18 -16,9 -16,-9" fill="#0f2338" stroke="#8fd3ff" stroke-width="1.4" />
            <polygon points="-6,-16 6,-16 14,-8 14,8 6,16 -6,16 -14,8 -14,-8" fill="url(#{pfx}-aesa-grid)" />
            <circle r="9" fill="none" stroke="{BLUE}" stroke-width="0.7" stroke-dasharray="3 2" opacity="0.8" />
            <circle r="3.2" fill="#9fe0ff" class="blink" />
        </g>
        <!-- Secondary Octagonal Array Face in perspective on East Face -->
        <polygon points="15,-56 25,-54 29,-40 24,-26 14,-28 11,-42" fill="#13283d" stroke="#4a7fa8" stroke-width="0.9" opacity="0.85" />
        <!-- Auxiliary HVAC cooling annex at base -->
        <rect x="14" y="-17" width="24" height="12" rx="1" fill="#2c3e44" stroke="#182429" stroke-width="0.8" />
    </g>""")

    # 11. Command data links (C2 hub)
    hub = (c2_x - 12, GROUND_Y - 36)
    links = [
        ((xband_x, GROUND_Y - 30), (580, 316)),
        ((point_x + 8, GROUND_Y - 22), (640, 340)),
        ((terminal_x + 10, GROUND_Y - 28), (700, 350)),
        ((silo_x, GROUND_Y - 12), (830, 350)),
        ((ewr_origin[0], ewr_origin[1]), (930, 318)),
    ]
    link_els = [
        f'<path d="M{n(hub[0])},{n(hub[1])} Q{n(c[0])},{n(c[1])} {n(p[0])},{n(p[1])}" />' for p, c in links
    ]
    link_els.append(f'<path d="M{n(hub[0])},{n(hub[1])} L{sat2[0]},{sat2[1] + 20}" />')
    body.append(
        f'<!-- Battle Management Data Links -->\n<g fill="none" stroke="{GOLD}" stroke-width="1.1" stroke-dasharray="4 6" opacity="0.55" class="dash">\n'
        + "\n".join(link_els)
        + "\n</g>"
    )

    # 12. Synchronized engagements
    body.append(
        engagement(
            f"{pfx}-icbm",
            pfx,
            quad_d(*icbm_cut),
            gbi_d,
            icbm_hit,
            begin=0,
            t_launch=0.32,
            t_hit=0.6,
            label=intercept,
            threat_scale=1.15,
        )
    )
    body.append(
        engagement(
            f"{pfx}-srbm",
            pfx,
            quad_d(*srbm_cut),
            terminal_d,
            srbm_hit,
            begin=4,
            t_launch=0.3,
            t_hit=0.5,
            label=intercept,
        )
    )
    body.append(
        engagement(
            f"{pfx}-cruise",
            pfx,
            cruise_d,
            point_d,
            cruise_hit,
            begin=8,
            t_launch=0.34,
            t_hit=0.44,
            label=intercept,
            threat_scale=0.85,
            interceptor_scale=0.8,
        )
    )

    # 13. Ground asset labels
    asset_labels = [
        ((icbm_tel_x + srbm_tel_x) / 2, lbl_launch, THREAT_SOFT, "middle"),
        (border_x, lbl_border, THREAT_SOFT, "middle"),
        (xband_x, lbl_xband, "#9fe0ff", "middle"),
        (point_x, lbl_point, GREEN, "middle"),
        (terminal_x, lbl_terminal, GOLD, "middle"),
        (c2_x, lbl_c2, "#d5ede9", "middle"),
        (silo_x, lbl_silo, INTERCEPTOR, "middle"),
        (city_x, lbl_city, "#ffcf70", "middle"),
        (ewr_x, lbl_ewr, BLUE, "middle"),
    ]
    label_els = []
    for x, t, c, a in asset_labels:
        spans = "".join(
            f'<tspan x="{n(x)}" dy="{0 if i == 0 else 10}">{part}</tspan>' for i, part in enumerate(t.split("|"))
        )
        label_els.append(f'<text y="{GROUND_Y + 17}" fill="{c}" text-anchor="{a}">{spans}</text>')
    body.append(
        '<!-- Asset Labels -->\n<g font-size="8" font-weight="800" letter-spacing="0.8">\n'
        + "\n".join(label_els)
        + "\n</g>"
    )

    # 14. HUD overlays
    body.append(f"""<!-- TOP HUD STATUS BAR -->
    <g font-size="11" font-weight="700" letter-spacing="1.5">
        <rect x="290" y="18" width="580" height="32" rx="16" fill="url(#{pfx}-hud-bg)" stroke="{THREAT_SOFT}" stroke-width="1.2" />
        <text x="314" y="38" fill="#fbf7f0">{hud_title}</text>
        <circle cx="{n(846 - len(hud_status) * 8.4 - 12)}" cy="34" r="4" fill="{GREEN}" class="pulse" />
        <circle cx="{n(846 - len(hud_status) * 8.4 - 12)}" cy="34" r="3" fill="{GREEN}" />
        <text x="846" y="38" fill="{GREEN}" text-anchor="end">{hud_status}</text>
    </g>""")

    legend_x0 = 400
    legend_els = []
    lx = legend_x0
    for text, kind in legend:
        if kind == "threat":
            legend_els.append(f'<line x1="{lx}" y1="{H - 37}" x2="{lx + 22}" y2="{H - 37}" stroke="{THREAT}" stroke-width="2.2" />')
        elif kind == "int":
            legend_els.append(f'<line x1="{lx}" y1="{H - 37}" x2="{lx + 22}" y2="{H - 37}" stroke="{INTERCEPTOR}" stroke-width="2.2" />')
        else:
            legend_els.append(f'<line x1="{lx}" y1="{H - 37}" x2="{lx + 22}" y2="{H - 37}" stroke="{GOLD}" stroke-width="1.5" stroke-dasharray="4 4" class="dash" />')
        legend_els.append(f'<text x="{lx + 30}" y="{H - 33}" fill="#bedbd6">{text}</text>')
        lx += 30 + len(text) * 7.6 + 34
    legend_w = lx - legend_x0 - 34 + 40
    legend_cx = W / 2
    shift = legend_cx - (legend_x0 - 20 + legend_w / 2)
    body.append(f"""<!-- Legend -->
    <g transform="translate({n(shift)}, 0)" font-size="10" font-weight="700" letter-spacing="1">
        <rect x="{legend_x0 - 20}" y="{H - 55}" width="{n(legend_w)}" height="36" rx="18" fill="url(#{pfx}-hud-bg)" stroke="rgba(107, 164, 217, 0.5)" stroke-width="1.1" />
        {"".join(legend_els)}
    </g>""")

    body.append(f"""<!-- Bottom-left corner badge -->
    <g font-size="10" font-weight="600" letter-spacing="1">
        <rect x="30" y="{H - 70}" width="250" height="50" rx="8" fill="url(#{pfx}-hud-bg)" stroke="rgba(107, 164, 217, 0.5)" stroke-width="1.1" />
        <text x="44" y="{H - 47}" fill="{GOLD}">{badge_l1}</text>
        <text x="44" y="{H - 31}" fill="#bedbd6">{badge_l2}</text>
    </g>
    <!-- Bottom-right corner badge -->
    <g font-size="10" font-weight="600" letter-spacing="1" text-anchor="end">
        <rect x="{W - 280}" y="{H - 70}" width="250" height="50" rx="8" fill="url(#{pfx}-hud-bg)" stroke="rgba(107, 164, 217, 0.5)" stroke-width="1.1" />
        <text x="{W - 44}" y="{H - 47}" fill="{BLUE}">{badge_r1}</text>
        <text x="{W - 44}" y="{H - 31}" fill="#bedbd6">{badge_r2}</text>
    </g>""")

    inner_content = "\n".join(body)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" class="ill" viewBox="0 0 {W} {H}">
{defs}
    <g clip-path="url(#{clip_id})">
{inner_content}
    </g>
</svg>"""


# ==============================================================================
# INJECTION AND LINKING INTO HTML
# ==============================================================================
def update_military_page(file_path: Path, lang: str = "en") -> None:
    content = file_path.read_text(encoding="utf-8")

    if lang == "hu":
        alt_text = "Határon átívelő rakétavédelmi rendszer többrétegű elfogási diagramja"
        cap_main = "A Határon Átívelő Rakétavédelmi Rendszer többrétegű elfogási architektúrája."
        cap_sub = "Űrszenzorok · Korai előrejelző radarok · Három elfogási réteg"
    else:
        alt_text = "Transborder Missile Defense System Layered Intercept Diagram"
        cap_main = "Layered engagement architecture of the Transborder Missile Defense System."
        cap_sub = "Space Sensors · Early Warning Radars · Three Intercept Tiers"

    img = f'<img class="ill" src="../icons/military/missile-defense-{lang}.svg" alt="{alt_text}" width="{W}" height="{H}" />'
    panel = (
        f'<div class="ill-panel">\n{img}\n<div class="ill-caption">\n'
        f"<span>{cap_main}</span>\n<span>{cap_sub}</span>\n</div>\n</div>\n"
    )

    existing = re.compile(
        r'(<section id="doctrine"[^>]*>.*?<div class="ill-panel">\s*)(?:<svg.*?</svg>|<img[^>]*class="ill"[^>]*>)(\s*<div class="ill-caption">)',
        re.DOTALL,
    )
    if existing.search(content):
        content = existing.sub(lambda m: m.group(1) + img + m.group(2), content, count=1)
    else:
        insert = re.compile(r'(<section id="doctrine"[^>]*>.*?<p class="section-intro">.*?</p>\s*)(<div class="card-grid">)', re.DOTALL)
        if not insert.search(content):
            raise ValueError(f"Could not find #doctrine section in {file_path}")
        content = insert.sub(lambda m: m.group(1) + panel + m.group(2), content, count=1)

    sys.path.insert(0, str(ROOT / "scripts"))
    from build_pages import format_and_remove_empty_lines

    formatted = format_and_remove_empty_lines(content)
    file_path.write_text(formatted, encoding="utf-8")
    print(f"Updated and formatted {file_path.relative_to(ROOT)}")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    print("Generating standalone Military SVGs...")
    for lang in ("en", "hu"):
        svg = build_missile_defense_svg(lang)
        svg = "\n".join(line for line in svg.splitlines() if line.strip())
        out_file = OUT_DIR / f"missile-defense-{lang}.svg"
        out_file.write_text(svg + "\n", encoding="utf-8")
        print(f"  Saved {out_file.relative_to(ROOT)} ({len(svg) / 1024:.1f} KB)")

    update_military_page(ROOT / "en" / "military.html", "en")
    update_military_page(ROOT / "hu" / "military.html", "hu")
    print("Military SVGs successfully generated and linked!")


if __name__ == "__main__":
    main()
