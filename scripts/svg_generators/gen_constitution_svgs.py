#!/usr/bin/env python3
"""
Generate structural, animated vector SVG constitutional architecture diagrams:
1. icons/leadership/offices-en.svg & offices-hu.svg (1160x520) for leadership.html
2. icons/governance/constitutional-offices-en.svg & constitutional-offices-hu.svg (1160x720)
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT_DIR = ROOT / "icons" / "leadership"
OUT_DIR.mkdir(parents=True, exist_ok=True)
GOV_DIR = ROOT / "icons" / "governance"
GOV_DIR.mkdir(parents=True, exist_ok=True)


def build_offices_svg(locale: str) -> str:
    is_hu = locale == "hu"

    # Top HUD Policy Pills (matching banking/network-en.svg)
    hud_left = "ALAPOKMÁNY · 1999–2026" if is_hu else "CONSTITUTION · 1999–2026"
    hud_right = "FÉKEK ÉS EGYENSÚLYOK" if is_hu else "CHECKS AND BALANCES"

    # 1. Head of State (Apex Orbital Core)
    hos_top = "ÁLLAMFŐ" if is_hu else "HEAD OF STATE"
    hos_bot = "NEMZETI EGYSÉG" if is_hu else "NATIONAL UNITY"

    # 2. Dictator (Top Left Strategic Core)
    dic_title = "DIKTÁTOR" if is_hu else "DICTATOR"
    dic_sub = "FŐPARANCSNOK · 2/3 VÉTÓ" if is_hu else "COMMAND · 2/3 VETO"
    dic_meta = "HATÁROZATLAN MANDÁTUM" if is_hu else "UNLIMITED MANDATE"

    # 3. Chancellor (Top Right Fiscal Core)
    ch_title = "KANCELLÁR" if is_hu else "CHANCELLOR"
    ch_sub = "KÖLTSÉGVETÉS · RENDELETEK" if is_hu else "BUDGET · DECREES"
    ch_meta = "DIKTÁTORI HELYETTES" if is_hu else "DEPUTY EXECUTIVE"

    # 4. Parliament (Lower Left Pillar - Hemicycle Diagram)
    par_title = "PARLAMENT" if is_hu else "PARLIAMENT"
    par_badge = "200 MANDÁTUM" if is_hu else "200 SEATS"
    cong_lbl = "KONGRESSZUS · 100" if is_hu else "CONGRESS · 100"
    cong_sub = "TÖRVÉNYHOZÁS" if is_hu else "LEGISLATION"
    sen_lbl = "SZENÁTUS · 100" if is_hu else "SENATE · 100"
    sen_sub = "KINEVEZÉS · BÍRÁK" if is_hu else "COUNSEL · JUDGES"

    # 5. President (Lower Center Upper - Orbital Compass Hub)
    pres_title = "ELNÖK" if is_hu else "PRESIDENT"
    pres_sub = "KORMÁNYFŐ · 5 ÉVES CIKLUS" if is_hu else "HEAD OF GOVT · 5-YEAR TERM"
    pres_meta = "KÖZIGAZGATÁS" if is_hu else "STATE ADMINISTRATION"

    # 6. Ministers (Lower Center Lower - 4-Node Cabinet Matrix)
    min_title = "MINISZTEREK" if is_hu else "MINISTERS"
    min_sub = "SZAKMINISZTÉRIUMOK" if is_hu else "EXECUTIVE CABINET"
    min_meta = "KONGRESSZUSI KONTROLL" if is_hu else "CONGRESS OVERSIGHT"

    # 7. Courts (Lower Right Pillar - 4-Tier Pyramid & Balance)
    crt_title = "BÍRÓSÁGOK" if is_hu else "COURTS"
    crt_badge = "FÜGGETLEN" if is_hu else "INDEPENDENT"
    sc_lbl = "LEGFELSŐBB BÍRÓSÁG · 7 ÉV" if is_hu else "SUPREME COURT · 7 YRS"
    sc_sub = "4 SZINT · NORMAKONTROLL" if is_hu else "4 TIERS · JUDICIAL REVIEW"

    # Bottom Conduit Legend (Minimalist)
    leg_app = "Államfői és kinevezés" if is_hu else "Sovereign and Appointments"
    leg_ele = "Választás és kontroll" if is_hu else "Elections and Oversight"
    leg_vet = "Stratégiai vétó" if is_hu else "Strategic Veto"
    leg_rev = "Normakontroll" if is_hu else "Judicial Review"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" class="ill" viewBox="0 0 1160 520">
    <defs>
        <clipPath id="ct-clip">
            <rect width="1160" height="520" rx="18" />
        </clipPath>
        <linearGradient id="ct-bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#020b14" />
            <stop offset="50%" stop-color="#041524" />
            <stop offset="100%" stop-color="#020912" />
        </linearGradient>
        <radialGradient id="ct-ambience" cx="50%" cy="32%" r="65%">
            <stop offset="0%" stop-color="#1A528F" stop-opacity="0.25" />
            <stop offset="45%" stop-color="#0c2c4e" stop-opacity="0.1" />
            <stop offset="100%" stop-color="#020b14" stop-opacity="0" />
        </radialGradient>
        <linearGradient id="ct-gold" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#fff8e3" />
            <stop offset="40%" stop-color="#dfba76" />
            <stop offset="75%" stop-color="#c29a57" />
            <stop offset="100%" stop-color="#755019" />
        </linearGradient>
        <linearGradient id="ct-sapphire" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#2268b5" />
            <stop offset="50%" stop-color="#0f396b" />
            <stop offset="100%" stop-color="#03162e" />
        </linearGradient>
        <linearGradient id="ct-card-red" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#1a0d18" />
            <stop offset="100%" stop-color="#06121c" />
        </linearGradient>
        <linearGradient id="ct-card-amber" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#1c150c" />
            <stop offset="100%" stop-color="#06131e" />
        </linearGradient>
        <linearGradient id="ct-card-green" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#082426" />
            <stop offset="100%" stop-color="#04131b" />
        </linearGradient>
        <linearGradient id="ct-card-blue" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#08243b" />
            <stop offset="100%" stop-color="#041320" />
        </linearGradient>
        <linearGradient id="ct-card-teal" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#072c2e" />
            <stop offset="100%" stop-color="#041719" />
        </linearGradient>
        <linearGradient id="ct-card-violet" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#191330" />
            <stop offset="100%" stop-color="#090a18" />
        </linearGradient>
        <linearGradient id="ct-tier1" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#4a2063" />
            <stop offset="50%" stop-color="#733996" />
            <stop offset="100%" stop-color="#4a2063" />
        </linearGradient>
        <linearGradient id="ct-tier2" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#37174d" />
            <stop offset="50%" stop-color="#5a2b78" />
            <stop offset="100%" stop-color="#37174d" />
        </linearGradient>
        <linearGradient id="ct-tier3" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#281038" />
            <stop offset="50%" stop-color="#431e5c" />
            <stop offset="100%" stop-color="#281038" />
        </linearGradient>
        <linearGradient id="ct-tier4" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#190924" />
            <stop offset="50%" stop-color="#2d1440" />
            <stop offset="100%" stop-color="#190924" />
        </linearGradient>
        <filter id="ct-shadow" x="-10%" y="-10%" width="120%" height="128%">
            <feDropShadow dx="0" dy="7" stdDeviation="6" flood-color="#000408" flood-opacity="0.65" />
        </filter>
        <style>
            @keyframes illPulse {{ 0% {{ transform: scale(0.65); opacity: 0.9; }} 75% {{ transform: scale(1.48); opacity: 0; }} 100% {{ opacity: 0; }} }}
            @keyframes illPulseSlow {{ 0% {{ transform: scale(0.88); opacity: 0.75; }} 75% {{ transform: scale(1.32); opacity: 0; }} 100% {{ opacity: 0; }} }}
            @keyframes illDash {{ to {{ stroke-dashoffset: -28; }} }}
            @keyframes illDashFast {{ to {{ stroke-dashoffset: -22; }} }}
            @keyframes illDashRev {{ to {{ stroke-dashoffset: 28; }} }}
            @keyframes illSpin {{ to {{ transform: rotate(360deg); }} }}
            @keyframes illSpinRev {{ to {{ transform: rotate(-360deg); }} }}
            @keyframes illRock {{ 0%, 100% {{ transform: rotate(-3deg); }} 50% {{ transform: rotate(3deg); }} }}
            @keyframes illNodeGlow {{ 0%, 100% {{ opacity: 0.55; }} 50% {{ opacity: 1; }} }}
            .spin {{ transform-box: fill-box; transform-origin: center; animation: illSpin 14s linear infinite; }}
            .spin-med {{ transform-box: fill-box; transform-origin: center; animation: illSpin 9s linear infinite; }}
            .spin-rev {{ transform-box: fill-box; transform-origin: center; animation: illSpinRev 11s linear infinite; }}
            .pulse {{ transform-box: fill-box; transform-origin: center; animation: illPulse 2.6s ease-out infinite; }}
            .pulse-slow {{ transform-box: fill-box; transform-origin: center; animation: illPulseSlow 3.8s ease-out infinite; }}
            .dash {{ stroke-dasharray: 8 6; animation: illDash 2.2s linear infinite; }}
            .dash-fast {{ stroke-dasharray: 6 5; animation: illDashFast 1.3s linear infinite; }}
            .dash-rev {{ stroke-dasharray: 8 6; animation: illDashRev 2.2s linear infinite; }}
            .rock {{ transform-box: fill-box; transform-origin: center; animation: illRock 4.5s ease-in-out infinite; }}
            .ng1 {{ animation: illNodeGlow 2.4s ease-in-out infinite 0s; }}
            .ng2 {{ animation: illNodeGlow 2.4s ease-in-out infinite 0.6s; }}
            .ng3 {{ animation: illNodeGlow 2.4s ease-in-out infinite 1.2s; }}
            .ng4 {{ animation: illNodeGlow 2.4s ease-in-out infinite 1.8s; }}
            @media (prefers-reduced-motion: reduce) {{
                .spin, .spin-med, .spin-rev, .pulse, .pulse-slow, .dash, .dash-fast, .dash-rev, .rock, .ng1, .ng2, .ng3, .ng4 {{
                    animation: none !important;
                }}
            }}
            text {{ font-family: "Manrope", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
        </style>
    </defs>

    <g clip-path="url(#ct-clip)">
        <!-- Deep Canvas & Subtle Structural Orbital Rings -->
        <rect width="1160" height="520" fill="url(#ct-bg)" />
        <rect width="1160" height="520" fill="url(#ct-ambience)" />
        <g fill="none" stroke="rgba(107, 164, 217, 0.07)" stroke-width="1">
            <circle cx="580" cy="240" r="145" />
            <circle cx="580" cy="240" r="245" stroke-dasharray="4 6" />
            <circle cx="580" cy="240" r="375" />
            <line x1="40" y1="240" x2="1120" y2="240" />
            <line x1="580" y1="40" x2="580" y2="475" />
        </g>

        <!-- Corner Reticles -->
        <g fill="none" stroke="#dfba76" stroke-width="1.6" opacity="0.5">
            <path d="M24 38 L24 22 L40 22" />
            <path d="M1136 38 L1136 22 L1120 22" />
            <path d="M24 482 L24 498 L40 498" />
            <path d="M1136 482 L1136 498 L1120 498" />
        </g>

        <!-- TOP HUD STATUS PILLS -->
        <g filter="url(#ct-shadow)">
            <rect x="40" y="18" width="290" height="34" rx="17" fill="#041824" stroke="#1A528F" stroke-width="1.4" />
            <line x1="60" y1="19" x2="310" y2="19" stroke="rgba(116, 185, 255, 0.25)" stroke-width="1" />
            <circle cx="62" cy="35" r="5.5" fill="#2ecc71" class="pulse" />
            <circle cx="62" cy="35" r="3.2" fill="#2ecc71" stroke="#a8e6cf" stroke-width="0.7" />
            <text x="78" y="39" fill="#fbf7f0" font-size="11.5" font-weight="800" letter-spacing="0.8">{hud_left}</text>

            <rect x="830" y="18" width="290" height="34" rx="17" fill="#041824" stroke="#c29a57" stroke-width="1.4" />
            <line x1="850" y1="19" x2="1100" y2="19" stroke="rgba(252, 237, 199, 0.25)" stroke-width="1" />
            <circle cx="852" cy="35" r="5.5" fill="#f5c46e" class="pulse" />
            <circle cx="852" cy="35" r="3.2" fill="#f5c46e" stroke="#fff8e3" stroke-width="0.7" />
            <text x="868" y="39" fill="#fbf7f0" font-size="11.5" font-weight="800" letter-spacing="0.8">{hud_right}</text>
        </g>

        <!-- ANIMATED STRUCTURAL POWER CONDUITS (WITH GLOW RAILS) -->
        <g fill="none" stroke-linecap="round">
            <path d="M510 118 C 455 118, 415 128, 360 128" stroke="rgba(223, 186, 118, 0.15)" stroke-width="7" />
            <path d="M650 118 C 705 118, 745 128, 800 128" stroke="rgba(223, 186, 118, 0.15)" stroke-width="7" />
            <path d="M580 198 L580 248" stroke="rgba(223, 186, 118, 0.15)" stroke-width="7" />
            <path d="M200 180 L200 250" stroke="rgba(255, 118, 117, 0.15)" stroke-width="7" />
            <path d="M960 180 L960 250" stroke="rgba(243, 156, 18, 0.15)" stroke-width="7" />
            <path d="M360 292 L425 292" stroke="rgba(0, 206, 201, 0.16)" stroke-width="7" />
            <path d="M360 410 L425 410" stroke="rgba(46, 204, 113, 0.16)" stroke-width="7" />
            <path d="M580 338 L580 366" stroke="rgba(116, 185, 255, 0.16)" stroke-width="7" />
            <path d="M800 292 L735 292" stroke="rgba(162, 155, 254, 0.16)" stroke-width="7" />
            <path d="M800 410 L735 410" stroke="rgba(162, 155, 254, 0.16)" stroke-width="7" />
        </g>
        <!-- Head of State <-> Dictator (Gold Arc) -->
        <path id="ct-hos-dic" d="M510 118 C 455 118, 415 128, 360 128" fill="none" stroke="#dfba76" stroke-width="2.2" class="dash" />
        <!-- Head of State <-> Chancellor (Gold Arc) -->
        <path id="ct-hos-ch" d="M650 118 C 705 118, 745 128, 800 128" fill="none" stroke="#dfba76" stroke-width="2.2" class="dash" />
        <!-- Head of State -> President (Gold Vertical) -->
        <path id="ct-hos-pres" d="M580 198 L580 248" fill="none" stroke="#dfba76" stroke-width="2.4" class="dash" />
        <!-- Dictator -> Parliament (Crimson Veto Conduit) -->
        <path id="ct-dic-par" d="M200 180 L200 250" fill="none" stroke="#ff7675" stroke-width="2.6" class="dash-fast" />
        <!-- Chancellor -> Courts (Amber Fiscal Oversight Conduit) -->
        <path id="ct-ch-crt" d="M960 180 L960 250" fill="none" stroke="#f39c12" stroke-width="2.6" class="dash-fast" />
        <!-- Parliament -> President (Emerald/Teal Democratic Mandate) -->
        <path id="ct-par-pres" d="M360 292 L425 292" fill="none" stroke="#00cec9" stroke-width="2.8" class="dash-fast" />
        <!-- Parliament -> Ministers (Teal Confirmation & Oversight) -->
        <path id="ct-par-min" d="M360 410 L425 410" fill="none" stroke="#2ecc71" stroke-width="2.4" class="dash-fast" />
        <!-- President -> Ministers (Sapphire Execution Transmission) -->
        <path id="ct-pres-min" d="M580 338 L580 366" fill="none" stroke="#74b9ff" stroke-width="2.8" class="dash-fast" />
        <!-- Courts -> President (Violet Judicial Arbitration & Appointments) -->
        <path id="ct-crt-pres" d="M800 292 L735 292" fill="none" stroke="#a29bfe" stroke-width="2.8" class="dash-rev" />
        <!-- Courts -> Ministers (Violet Constitutional Review) -->
        <path id="ct-crt-min" d="M800 410 L735 410" fill="none" stroke="#a29bfe" stroke-width="2.4" class="dash-rev" />
        <!-- Courts -> Parliament Lower Constitutional Review Arc -->
        <path id="ct-crt-par" d="M830 454 C 700 478, 460 478, 330 454" fill="none" stroke="rgba(162, 155, 254, 0.5)" stroke-width="1.8" class="dash-rev" />

        <!-- Animated Energy Dots on Conduits -->
        <circle r="4" fill="#fcedc7"><animateMotion dur="3.0s" repeatCount="indefinite"><mpath href="#ct-hos-dic" /></animateMotion></circle>
        <circle r="4" fill="#fcedc7"><animateMotion dur="3.0s" repeatCount="indefinite"><mpath href="#ct-hos-ch" /></animateMotion></circle>
        <circle r="4" fill="#dfba76"><animateMotion dur="2.2s" repeatCount="indefinite"><mpath href="#ct-hos-pres" /></animateMotion></circle>
        <circle r="4.5" fill="#ff7675"><animateMotion dur="1.8s" repeatCount="indefinite"><mpath href="#ct-dic-par" /></animateMotion></circle>
        <circle r="4.5" fill="#f39c12"><animateMotion dur="1.8s" repeatCount="indefinite"><mpath href="#ct-ch-crt" /></animateMotion></circle>
        <circle r="4.5" fill="#00cec9"><animateMotion dur="1.6s" repeatCount="indefinite"><mpath href="#ct-par-pres" /></animateMotion></circle>
        <circle r="4" fill="#2ecc71"><animateMotion dur="1.9s" repeatCount="indefinite"><mpath href="#ct-par-min" /></animateMotion></circle>
        <circle r="4" fill="#74b9ff"><animateMotion dur="1.3s" repeatCount="indefinite"><mpath href="#ct-pres-min" /></animateMotion></circle>
        <circle r="4.5" fill="#a29bfe"><animateMotion dur="1.6s" repeatCount="indefinite"><mpath href="#ct-crt-pres" /></animateMotion></circle>
        <circle r="4" fill="#a29bfe"><animateMotion dur="1.9s" repeatCount="indefinite"><mpath href="#ct-crt-min" /></animateMotion></circle>
        <circle r="4" fill="#a29bfe"><animateMotion dur="5.2s" repeatCount="indefinite"><mpath href="#ct-crt-par" /></animateMotion></circle>

        <!-- 1. APEX CORE: HEAD OF STATE -->
        <g transform="translate(580, 118)">
            <!-- Pulsing Sovereign Aura -->
            <circle class="pulse-slow" cx="0" cy="0" r="68" fill="none" stroke="rgba(223, 186, 118, 0.35)" stroke-width="1.5" />
            <circle cx="0" cy="0" r="56" fill="url(#ct-sapphire)" stroke="#dfba76" stroke-width="2.2" filter="url(#ct-shadow)" />
            <circle cx="0" cy="0" r="51" fill="none" stroke="rgba(252, 237, 199, 0.22)" stroke-width="0.9" />
            <!-- Counter-Rotating Segmented Rings -->
            <g class="spin">
                <circle cx="0" cy="0" r="45" fill="none" stroke="url(#ct-gold)" stroke-width="5" stroke-dasharray="14 10" />
            </g>
            <g class="spin-rev">
                <circle cx="0" cy="0" r="36" fill="none" stroke="#7fc0f7" stroke-width="2" stroke-dasharray="6 8" />
            </g>
            <!-- Sovereign Seal Core -->
            <circle cx="0" cy="0" r="28" fill="#02101e" stroke="#fcedc7" stroke-width="1.5" />
            <circle cx="0" cy="0" r="22" fill="url(#ct-gold)" stroke="#fff8e3" stroke-width="0.7" />
            <!-- Faceted National Pyramid & Sovereign Star Emblem -->
            <polygon points="-11,7 0,-9 0,7" fill="#031322" />
            <polygon points="0,-9 11,7 0,7" fill="#0d2c4d" />
            <polygon points="-4.5,7 0,0 4.5,7" fill="url(#ct-gold)" />
            <polygon points="0,-14 1.2,-11.5 3.8,-11.5 1.7,-10 2.5,-7.5 0,-9 -2.5,-7.5 -1.7,-10 -3.8,-11.5 -1.2,-11.5" fill="#02101e" />

            <!-- Top & Bottom Clean Pill Badges -->
            <rect x="-105" y="-90" width="210" height="28" rx="14" fill="#041824" stroke="#dfba76" stroke-width="1.5" filter="url(#ct-shadow)" />
            <text x="0" y="-71.5" fill="#fcedc7" font-size="13" font-weight="800" text-anchor="middle" letter-spacing="1.2">{hos_top}</text>

            <rect x="-105" y="60" width="210" height="24" rx="12" fill="#041824" stroke="#6BA4D9" stroke-width="1.4" filter="url(#ct-shadow)" />
            <text x="0" y="75.5" fill="#7fc0f7" font-size="11" font-weight="800" text-anchor="middle" letter-spacing="0.8">{hos_bot}</text>
        </g>

        <!-- 2. TOP LEFT WING: DICTATOR -->
        <g transform="translate(200, 128)">
            <rect x="-160" y="-52" width="320" height="104" rx="16" fill="url(#ct-card-red)" stroke="#d63031" stroke-width="2" filter="url(#ct-shadow)" />
            <line x1="-142" y1="-51" x2="142" y2="-51" stroke="rgba(255, 118, 117, 0.35)" stroke-width="1" />
            <!-- Kinetic Command Rotor & Sovereign Shield Star -->
            <g transform="translate(-105, 0)">
                <circle class="pulse" cx="0" cy="0" r="32" fill="none" stroke="rgba(255, 118, 117, 0.45)" stroke-width="1.4" />
                <circle cx="0" cy="0" r="28" fill="#1c080a" stroke="#ff7675" stroke-width="1.6" />
                <g class="spin-med">
                    <circle cx="0" cy="0" r="21" fill="none" stroke="#dfba76" stroke-width="3" stroke-dasharray="7 6" />
                </g>
                <!-- Command Aegis Shield & 8-Point Star -->
                <path d="M0 -14 L11 -10 L11 -1 C11 7 0 14 0 14 C0 14 -11 7 -11 -1 L-11 -10 Z" fill="#2e0b0e" stroke="#dfba76" stroke-width="1.2" />
                <path d="M0 -9 L2.5 -2.5 L9 0 L2.5 2.5 L0 9 L-2.5 2.5 L-9 0 L-2.5 -2.5 Z" fill="url(#ct-gold)" />
                <circle cx="0" cy="0" r="2" fill="#fff8e3" />
            </g>
            <!-- Clean Typography -->
            <text x="-60" y="-13" fill="#ff7675" font-size="16" font-weight="800" letter-spacing="0.8">{dic_title}</text>
            <text x="-60" y="8" fill="#fbf7f0" font-size="11.5" font-weight="700">{dic_sub}</text>
            <line x1="-60" y1="20" x2="140" y2="20" stroke="rgba(255, 118, 117, 0.28)" stroke-width="1" />
            <text x="-60" y="36" fill="#bed5e8" font-size="10.5" font-weight="600">{dic_meta}</text>
        </g>

        <!-- 3. TOP RIGHT WING: CHANCELLOR -->
        <g transform="translate(960, 128)">
            <rect x="-160" y="-52" width="320" height="104" rx="16" fill="url(#ct-card-amber)" stroke="#f39c12" stroke-width="2" filter="url(#ct-shadow)" />
            <line x1="-142" y1="-51" x2="142" y2="-51" stroke="rgba(243, 156, 18, 0.35)" stroke-width="1" />
            <!-- Kinetic Fiscal Rotor & Chancellery Seal Ledger -->
            <g transform="translate(-105, 0)">
                <circle class="pulse" cx="0" cy="0" r="32" fill="none" stroke="rgba(243, 156, 18, 0.45)" stroke-width="1.4" />
                <circle cx="0" cy="0" r="28" fill="#211504" stroke="#f39c12" stroke-width="1.6" />
                <g class="spin-rev">
                    <circle cx="0" cy="0" r="21" fill="none" stroke="#dfba76" stroke-width="3" stroke-dasharray="7 6" />
                </g>
                <!-- Hexagonal Treasury Vault & Fiscal Pillars -->
                <polygon points="0,-13 11,-6.5 11,6.5 0,13 -11,6.5 -11,-6.5" fill="#2e1d05" stroke="#f39c12" stroke-width="1.4" />
                <rect x="-6.5" y="-5" width="2.8" height="10" rx="0.6" fill="url(#ct-gold)" />
                <rect x="-1.4" y="-7" width="2.8" height="14" rx="0.6" fill="#fff8e3" />
                <rect x="3.7" y="-5" width="2.8" height="10" rx="0.6" fill="url(#ct-gold)" />
            </g>
            <!-- Clean Typography -->
            <text x="-60" y="-13" fill="#f39c12" font-size="16" font-weight="800" letter-spacing="0.8">{ch_title}</text>
            <text x="-60" y="8" fill="#fbf7f0" font-size="11.5" font-weight="700">{ch_sub}</text>
            <line x1="-60" y1="20" x2="140" y2="20" stroke="rgba(243, 156, 18, 0.28)" stroke-width="1" />
            <text x="-60" y="36" fill="#bed5e8" font-size="10.5" font-weight="600">{ch_meta}</text>
        </g>

        <!-- 4. LOWER LEFT PILLAR: PARLIAMENT (HEMICYCLE CHAMBER DIAGRAM) -->
        <g transform="translate(200, 352)">
            <rect x="-160" y="-102" width="320" height="204" rx="16" fill="url(#ct-card-green)" stroke="#2ecc71" stroke-width="2" filter="url(#ct-shadow)" />
            <line x1="-142" y1="-101" x2="142" y2="-101" stroke="rgba(46, 204, 113, 0.35)" stroke-width="1" />
            <!-- Header & Seat Count Pill -->
            <text x="-136" y="-71" fill="#fbf7f0" font-size="15" font-weight="800" letter-spacing="0.6">{par_title}</text>
            <rect x="26" y="-87" width="114" height="22" rx="11" fill="#092c1c" stroke="#2ecc71" stroke-width="1.2" />
            <text x="83" y="-72.5" fill="#a8e6cf" font-size="10" font-weight="800" text-anchor="middle">{par_badge}</text>

            <!-- Structural Kinetic Bicameral Hemicycle -->
            <g transform="translate(0, 24)">
                <!-- Outer Chamber Acoustic Ring -->
                <path d="M-78 0 A 78 78 0 0 1 78 0" fill="none" stroke="rgba(223, 186, 118, 0.22)" stroke-width="1.2" />
                <!-- Outer Senate Arc (Gold, 100 Senators) -->
                <path d="M-68 0 A 68 68 0 0 1 68 0" fill="none" stroke="rgba(223, 186, 118, 0.18)" stroke-width="12" />
                <path d="M-68 0 A 68 68 0 0 1 68 0" fill="none" stroke="#dfba76" stroke-width="8.5" stroke-dasharray="6.5 3.8" class="dash" />
                <!-- Middle Tier Aisle -->
                <path d="M-57.5 0 A 57.5 57.5 0 0 1 57.5 0" fill="none" stroke="rgba(168, 230, 207, 0.18)" stroke-width="1" stroke-dasharray="2 4" />
                <!-- Inner Congress Arc (Emerald, 100 Representatives) -->
                <path d="M-47 0 A 47 47 0 0 1 47 0" fill="none" stroke="rgba(46, 204, 113, 0.18)" stroke-width="12" />
                <path d="M-47 0 A 47 47 0 0 1 47 0" fill="none" stroke="#2ecc71" stroke-width="8.5" stroke-dasharray="6.5 3.8" class="dash-rev" />
                <!-- Inner Rostrum Bench Arc -->
                <path d="M-31 0 A 31 31 0 0 1 31 0" fill="none" stroke="#00cec9" stroke-width="3" stroke-dasharray="4 3" opacity="0.7" />
                <!-- Radial Chamber Aisle Spokes -->
                <line x1="-82" y1="0" x2="82" y2="0" stroke="rgba(168, 230, 207, 0.4)" stroke-width="1.4" />
                <line x1="0" y1="0" x2="0" y2="-78" stroke="rgba(168, 230, 207, 0.25)" stroke-width="1" stroke-dasharray="3 3" />
                <line x1="0" y1="0" x2="-54" y2="-54" stroke="rgba(168, 230, 207, 0.2)" stroke-width="0.9" stroke-dasharray="2 3" />
                <line x1="0" y1="0" x2="54" y2="-54" stroke="rgba(168, 230, 207, 0.2)" stroke-width="0.9" stroke-dasharray="2 3" />
                <!-- Center Speaker's Podium & Plenary Hub -->
                <circle class="pulse" cx="0" cy="0" r="19" fill="none" stroke="#2ecc71" stroke-width="1.2" />
                <circle cx="0" cy="0" r="13" fill="#072618" stroke="#dfba76" stroke-width="1.8" />
                <circle cx="0" cy="0" r="5" fill="url(#ct-gold)" />
            </g>

            <line x1="-136" y1="36" x2="136" y2="36" stroke="rgba(46, 204, 113, 0.28)" stroke-width="1" />
            <line x1="0" y1="42" x2="0" y2="86" stroke="rgba(46, 204, 113, 0.25)" stroke-width="1" />

            <!-- Congress vs Senate Labels -->
            <text x="-72" y="61" fill="#2ecc71" font-size="11.5" font-weight="800" text-anchor="middle">{cong_lbl}</text>
            <text x="-72" y="79" fill="#bed5e8" font-size="10" font-weight="600" text-anchor="middle">{cong_sub}</text>

            <text x="72" y="61" fill="#dfba76" font-size="11.5" font-weight="800" text-anchor="middle">{sen_lbl}</text>
            <text x="72" y="79" fill="#bed5e8" font-size="10" font-weight="600" text-anchor="middle">{sen_sub}</text>
        </g>

        <!-- 5. PRESIDENT NODE -->
        <g transform="translate(580, 294)">
            <rect x="-155" y="-44" width="310" height="88" rx="16" fill="url(#ct-card-blue)" stroke="#0984e3" stroke-width="2" filter="url(#ct-shadow)" />
            <line x1="-138" y1="-43" x2="138" y2="-43" stroke="rgba(116, 185, 255, 0.35)" stroke-width="1" />
            <!-- Kinetic Compass Rose & Executive Dome Core -->
            <g transform="translate(-105, 0)">
                <circle class="pulse" cx="0" cy="0" r="28" fill="none" stroke="rgba(116, 185, 255, 0.45)" stroke-width="1.3" />
                <circle cx="0" cy="0" r="24" fill="#072742" stroke="#74b9ff" stroke-width="1.6" />
                <g class="spin">
                    <circle cx="0" cy="0" r="18" fill="none" stroke="#74b9ff" stroke-width="2" stroke-dasharray="5 5" />
                </g>
                <polygon points="0,-13 3.2,-3.2 13,0 3.2,3.2 0,13 -3.2,3.2 -13,0 -3.2,-3.2" fill="url(#ct-gold)" />
                <circle cx="0" cy="0" r="3" fill="#072742" stroke="#fff8e3" stroke-width="1.2" />
            </g>
            <!-- Clean Typography -->
            <text x="-60" y="-12" fill="#74b9ff" font-size="15.5" font-weight="800" letter-spacing="0.8">{pres_title}</text>
            <text x="-60" y="9" fill="#fbf7f0" font-size="11" font-weight="700">{pres_sub}</text>
            <text x="-60" y="28" fill="#7fc0f7" font-size="10" font-weight="600">{pres_meta}</text>
        </g>

        <!-- 6. MINISTERS (CABINET) NODE -->
        <g transform="translate(580, 410)">
            <rect x="-155" y="-44" width="310" height="88" rx="16" fill="url(#ct-card-teal)" stroke="#00cec9" stroke-width="2" filter="url(#ct-shadow)" />
            <line x1="-138" y1="-43" x2="138" y2="-43" stroke="rgba(0, 206, 201, 0.35)" stroke-width="1" />
            <!-- Kinetic 4-Node Cabinet Portfolio Matrix -->
            <g transform="translate(-105, 0)">
                <circle cx="0" cy="0" r="24" fill="#023230" stroke="#00cec9" stroke-width="1.6" />
                <circle cx="0" cy="0" r="20" fill="none" stroke="rgba(129, 236, 236, 0.2)" stroke-width="0.8" />
                <line x1="-12" y1="0" x2="12" y2="0" stroke="rgba(129, 236, 236, 0.45)" stroke-width="1.2" />
                <line x1="0" y1="-12" x2="0" y2="12" stroke="rgba(129, 236, 236, 0.45)" stroke-width="1.2" />
                <rect x="-12" y="-12" width="9" height="9" rx="2.2" fill="#00cec9" stroke="#e0ffff" stroke-width="0.6" class="ng1" />
                <rect x="3" y="-12" width="9" height="9" rx="2.2" fill="#74b9ff" stroke="#e3f2fd" stroke-width="0.6" class="ng2" />
                <rect x="-12" y="3" width="9" height="9" rx="2.2" fill="#dfba76" stroke="#fff8e3" stroke-width="0.6" class="ng3" />
                <rect x="3" y="3" width="9" height="9" rx="2.2" fill="#2ecc71" stroke="#e8f8f0" stroke-width="0.6" class="ng4" />
                <circle cx="0" cy="0" r="2.5" fill="#fff8e3" />
            </g>
            <!-- Clean Typography -->
            <text x="-60" y="-12" fill="#00cec9" font-size="15.5" font-weight="800" letter-spacing="0.8">{min_title}</text>
            <text x="-60" y="9" fill="#fbf7f0" font-size="11" font-weight="700">{min_sub}</text>
            <text x="-60" y="28" fill="#81ecec" font-size="10" font-weight="600">{min_meta}</text>
        </g>

        <!-- 7. LOWER RIGHT PILLAR: COURTS (4-TIER PYRAMID & PRECISION BALANCE) -->
        <g transform="translate(960, 352)">
            <rect x="-160" y="-102" width="320" height="204" rx="16" fill="url(#ct-card-violet)" stroke="#9b59b6" stroke-width="2" filter="url(#ct-shadow)" />
            <line x1="-142" y1="-101" x2="142" y2="-101" stroke="rgba(162, 155, 254, 0.35)" stroke-width="1" />
            <!-- Header & Independence Pill -->
            <text x="-136" y="-71" fill="#fbf7f0" font-size="15" font-weight="800" letter-spacing="0.6">{crt_title}</text>
            <rect x="32" y="-87" width="108" height="22" rx="11" fill="#251034" stroke="#9b59b6" stroke-width="1.2" />
            <text x="86" y="-72.5" fill="#dcdde1" font-size="10" font-weight="800" text-anchor="middle">{crt_badge}</text>

            <!-- Structural 4-Tier Judicial Pyramid + Animated Precision Balance -->
            <g transform="translate(0, -14)">
                <!-- Oscillating Scales of Justice at Pyramid Apex -->
                <g transform="translate(0, -30)">
                    <rect x="-9" y="14.5" width="18" height="2.8" rx="1" fill="url(#ct-gold)" />
                    <line x1="0" y1="-4" x2="0" y2="15" stroke="url(#ct-gold)" stroke-width="2.2" />
                    <g class="rock">
                        <line x1="-24" y1="1.5" x2="24" y2="1.5" stroke="#fcedc7" stroke-width="2" stroke-linecap="round" />
                        <!-- Left Pan Chains & Dish -->
                        <line x1="-24" y1="1.5" x2="-29" y2="10" stroke="#dfba76" stroke-width="0.9" />
                        <line x1="-24" y1="1.5" x2="-19" y2="10" stroke="#dfba76" stroke-width="0.9" />
                        <path d="M-31 10 Q-24 14.5 -17 10 Z" fill="url(#ct-gold)" stroke="#fff8e3" stroke-width="0.6" />
                        <!-- Right Pan Chains & Dish -->
                        <line x1="24" y1="1.5" x2="19" y2="10" stroke="#dfba76" stroke-width="0.9" />
                        <line x1="24" y1="1.5" x2="29" y2="10" stroke="#dfba76" stroke-width="0.9" />
                        <path d="M17 10 Q24 14.5 31 10 Z" fill="url(#ct-gold)" stroke="#fff8e3" stroke-width="0.6" />
                    </g>
                    <circle cx="0" cy="1.5" r="3" fill="#fff8e3" stroke="#c29a57" stroke-width="1" />
                </g>

                <!-- 4 Ascending Judicial Tier Bars with Gradient Illumination -->
                <rect x="-36" y="-8" width="72" height="10" rx="5" fill="url(#ct-tier1)" stroke="#fcedc7" stroke-width="1.1" class="ng1" />
                <rect x="-58" y="6" width="116" height="10" rx="5" fill="url(#ct-tier2)" stroke="#a29bfe" stroke-width="1" class="ng2" />
                <rect x="-80" y="20" width="160" height="10" rx="5" fill="url(#ct-tier3)" stroke="#9b59b6" stroke-width="0.9" class="ng3" />
                <rect x="-102" y="34" width="204" height="10" rx="5" fill="url(#ct-tier4)" stroke="#7d3c98" stroke-width="0.9" class="ng4" />
            </g>

            <line x1="-136" y1="40" x2="136" y2="40" stroke="rgba(155, 89, 182, 0.3)" stroke-width="1" />

            <!-- Clean Judicial Summary -->
            <text x="0" y="63" fill="#fcedc7" font-size="11.5" font-weight="800" text-anchor="middle">{sc_lbl}</text>
            <text x="0" y="82" fill="#bed5e8" font-size="10.5" font-weight="600" text-anchor="middle">{sc_sub}</text>
        </g>

        <!-- BOTTOM CONDUIT LEGEND -->
        <g transform="translate(40, 480)">
            <rect x="0" y="0" width="1080" height="28" rx="14" fill="#04121e" stroke="rgba(107, 164, 217, 0.28)" stroke-width="1.1" />

            <line x1="36" y1="14" x2="62" y2="14" stroke="#dfba76" stroke-width="2.4" stroke-dasharray="5 3" />
            <circle cx="62" cy="14" r="3.5" fill="#dfba76" />
            <text x="72" y="17.5" fill="#fcedc7" font-size="10" font-weight="700">{leg_app}</text>

            <line x1="320" y1="14" x2="346" y2="14" stroke="#00cec9" stroke-width="2.4" stroke-dasharray="5 3" />
            <polygon points="353,14 345,10.5 345,17.5" fill="#00cec9" />
            <text x="362" y="17.5" fill="#81ecec" font-size="10" font-weight="700">{leg_ele}</text>

            <line x1="600" y1="14" x2="626" y2="14" stroke="#ff7675" stroke-width="2.4" stroke-dasharray="5 3" />
            <polygon points="633,14 625,10.5 625,17.5" fill="#ff7675" />
            <text x="642" y="17.5" fill="#ff7675" font-size="10" font-weight="700">{leg_vet}</text>

            <line x1="850" y1="14" x2="876" y2="14" stroke="#a29bfe" stroke-width="2.4" stroke-dasharray="5 3" />
            <polygon points="883,14 875,10.5 875,17.5" fill="#a29bfe" />
            <text x="892" y="17.5" fill="#dcdde1" font-size="10" font-weight="700">{leg_rev}</text>
        </g>
    </g>
</svg>"""


def build_governance_offices_svg(locale: str) -> str:
    is_hu = locale == "hu"
    title_txt = "Waikiki részletes alkotmányos tisztségei" if is_hu else "Detailed constitutional offices of Waikiki"
    desc_txt = (
        "Részletes alkotmányos ábra a Diktátorral, Kancellárral, Elnökkel, miniszterekkel, Parlamenttel, Kongresszussal, Szenátussal, Legfelsőbb Bírósággal és alsóbb bíróságokkal."
        if is_hu
        else "A detailed constitutional chart showing the Dictator, Chancellor, President, Cabinet, Parliament, Congress, Senate, Supreme Court and lower courts."
    )

    k_size = "8.8px" if is_hu else "9.5px"
    k_space = ".8px" if is_hu else "1.2px"
    t_space = ".4px" if is_hu else ".55px"
    b_size = "10.2px" if is_hu else "11px"
    f_size = "9.2px" if is_hu else "10px"
    n_size = "8.2px" if is_hu else "8.8px"
    n_space = ".35px" if is_hu else ".6px"

    lbl_deputy = "HELYETTES" if is_hu else "DEPUTY"
    lbl_exec_m = "VÉGREHAJTÓ HATALOM" if is_hu else "EXECUTIVE MANDATE"
    lbl_leg_a = "TÖRVÉNYHOZÁSI HATALOM" if is_hu else "LEGISLATIVE AUTHORITY"
    lbl_elects = "MEGVÁLASZTJA" if is_hu else "ELECTS"
    lbl_confirms = "JÓVÁHAGYJA" if is_hu else "CONFIRMS"
    lbl_rec = "AZ ELNÖK JAVASLATÁRA" if is_hu else "PRESIDENT'S RECOMMENDATION"

    dic_k = "ÁLLAMFŐ · KORLÁTLAN MANDÁTUM" if is_hu else "HEAD OF STATE · UNLIMITED TERM"
    dic_t = "DIKTÁTOR" if is_hu else "DICTATOR"
    dic_b = "Törvényeket ír alá vagy vétóz · Kancellárt nevez ki" if is_hu else "Signs or vetoes laws · appoints Chancellor"

    ch_k = "FOLYTONOSSÁG" if is_hu else "CONTINUITY"
    ch_t = "KANCELLÁR" if is_hu else "CHANCELLOR"
    ch_b = "A Diktátor helyettese" if is_hu else "Deputy to the Dictator"
    ch_f = "A Költségvetési Tanács elnöke" if is_hu else "President of the Budget Council"

    pr_k = "KORMÁNYZATI VEZETÉS" if is_hu else "GOVERNMENT LEADERSHIP"
    pr_t = "ELNÖK" if is_hu else "PRESIDENT"
    pr_b = "Irányítja a kormány általános politikáját" if is_hu else "Directs general government policy"
    pr_f = "Összehangol a Diktátorral és a Szenátussal" if is_hu else "Coordinates with Dictator and Senate"

    pa_k = "KÉTKAMARÁS TÖRVÉNYHOZÁS" if is_hu else "BICAMERAL LEGISLATURE"
    pa_t = "PARLAMENT" if is_hu else "PARLIAMENT"
    pa_b = "Kongresszus + Szenátus · 200 szavazat" if is_hu else "Congress + Senate · 200 votes"
    pa_f = "Törvényt alkot és ellenőrzi a Kormányt" if is_hu else "Makes laws and oversees Government"

    mi_k = "VÉGREHAJTÓ IGAZGATÁS" if is_hu else "EXECUTIVE ADMINISTRATION"
    # Rule 1: Prefer "and" / "és" over ampersand ("&")
    mi_t = "MINISZTEREK ÉS KABINET" if is_hu else "MINISTERS AND CABINET"
    mi_b = "Törvényjavaslatokat tesznek és tárcákat vezetnek" if is_hu else "Propose bills and manage portfolios"
    mi_f = "A Kongresszus jóváhagyja a miniszteri listát" if is_hu else "Congress approves the ministerial list"

    co_k = "VÁLASZTOTT KAMARA" if is_hu else "ELECTED CHAMBER"
    co_t = "KONGRESSZUS" if is_hu else "CONGRESS"
    co_b = "Megválasztja az Elnököt és a Kormányt" if is_hu else "Elects the President and Government"
    co_f = "100 képviselő" if is_hu else "100 representatives"

    se_k = "ALKOTMÁNYOS KAMARA" if is_hu else "CONSTITUTIONAL CHAMBER"
    se_t = "SZENÁTUS" if is_hu else "SENATE"
    se_b = "Összetételét a Diktátor határozza meg" if is_hu else "Composition set by the Dictator"
    se_f = "100 szenátor · jóváhagyja a Legfelsőbb Bíróságot" if is_hu else "100 senators · confirms Supreme Court"

    mp_k = "MINISZTERI HATÁSKÖRÖK" if is_hu else "MINISTERIAL POWERS"
    mp_b = "Tárcarendeletet alkotnak · népszavazást kezdeményeznek" if is_hu else "Issue portfolio decrees · initiate referendums"
    mp_f = "Egyéni felelősség a közigazgatási szakterületekért" if is_hu else "Individual responsibility for public administration"

    sc_k = "ALKOTMÁNYOSSÁGI VIZSGÁLAT" if is_hu else "JUDICIAL REVIEW"
    sc_t = "LEGFELSŐBB BÍRÓSÁG" if is_hu else "SUPREME COURT"
    sc_t_attr = ' font-size="16" font-weight="800" letter-spacing=".25" fill="#fff9e9"' if is_hu else ' class="t"'
    sc_f = "Megsemmisíti az alkotmányellenes jogszabályokat" if is_hu else "Invalidates unconstitutional legislation"

    ju_k = "NÉGYSZINTŰ IGAZSÁGSZOLGÁLTATÁS" if is_hu else "FOUR-LEVEL JUDICIARY"
    ju_b = "Tartományi · regionális · megyei bíróságok" if is_hu else "Provincial · Regional · County courts"
    ju_f = "Független bírói igazgatás" if is_hu else "Independent judicial administration"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" class="ill" viewBox="0 0 1160 720" role="img" aria-labelledby="gco-title gco-desc">
  <title id="gco-title">{title_txt}</title><desc id="gco-desc">{desc_txt}</desc>
  <defs>
    <linearGradient id="gco-bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#041920"/><stop offset=".55" stop-color="#062232"/><stop offset="1" stop-color="#041220"/></linearGradient>
    <radialGradient id="gco-amb" cx=".5" cy=".25" r=".65"><stop stop-color="#185a73" stop-opacity=".28"/><stop offset="1" stop-color="#041220" stop-opacity="0"/></radialGradient>
    <linearGradient id="gco-apex" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#185972"/><stop offset=".55" stop-color="#0d3952"/><stop offset="1" stop-color="#072136"/></linearGradient>
    <linearGradient id="gco-teal" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#114957"/><stop offset="1" stop-color="#07262f"/></linearGradient>
    <linearGradient id="gco-exec" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#0f5663"/><stop offset="1" stop-color="#072d36"/></linearGradient>
    <linearGradient id="gco-amber" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#4f3a14"/><stop offset="1" stop-color="#271c07"/></linearGradient>
    <linearGradient id="gco-violet" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#3d2d63"/><stop offset="1" stop-color="#1f1738"/></linearGradient>
    <linearGradient id="gco-gold" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff6d9"/><stop offset=".45" stop-color="#dfba76"/><stop offset="1" stop-color="#8c6422"/></linearGradient>
    <filter id="gco-sh" x="-10%" y="-10%" width="120%" height="128%"><feDropShadow dx="0" dy="6" stdDeviation="5" flood-color="#00060c" flood-opacity=".6"/></filter>
    <style>text{{font-family:Manrope,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;text-anchor:middle}}.k{{font-size:{k_size};font-weight:800;letter-spacing:{k_space};fill:#a9dfe4}}.t{{font-size:17px;font-weight:800;letter-spacing:{t_space};fill:#fff9e9}}.b{{font-size:{b_size};font-weight:600;fill:#d0e5e6}}.f{{font-size:{f_size};font-weight:700;fill:#a7ced3}}.n{{font-size:{n_size};font-weight:800;letter-spacing:{n_space};fill:#f5dca6}}</style>
  </defs>
  <rect width="1160" height="720" rx="24" fill="url(#gco-bg)"/><rect width="1160" height="720" rx="24" fill="url(#gco-amb)"/>
  <g opacity=".14" stroke="#84cbd8" stroke-width=".7" stroke-dasharray="3 8"><path d="M45 72H1115M45 175H1115M45 310H1115M45 445H1115M45 585H1115M45 675H1115"/><path d="M55 28V688M290 28V688M580 28V688M870 28V688M1105 28V688"/></g>
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="M580 147V170H205V195M580 147V195M580 147V170H955V195" stroke="rgba(223,186,118,.15)" stroke-width="7"/>
    <path d="M580 147V170H205V195M580 147V195M580 147V170H955V195" stroke="#dfba76" stroke-width="2.2"/>
    <path d="M580 295V330M580 426V465" stroke="rgba(112,210,209,.16)" stroke-width="7"/>
    <path d="M580 295V330M580 426V465" stroke="#70d2d1" stroke-width="2.4"/>
    <path d="M430 245H385V455H355M730 245H775V455H805" stroke="rgba(223,186,118,.14)" stroke-width="6"/>
    <path d="M430 245H385V455H355M730 245H775V455H805" stroke="#dfba76" stroke-width="2" stroke-dasharray="6 7"/>
    <path d="M580 555V585M730 625H765" stroke="rgba(183,161,239,.16)" stroke-width="6"/>
    <path d="M580 555V585M730 625H765" stroke="#b7a1ef" stroke-width="2.2" stroke-dasharray="5 6"/>
    <path d="M955 295V380H755V572H670V585" stroke="rgba(223,186,118,.12)" stroke-width="5"/>
    <path d="M955 295V380H755V572H670V585" stroke="#dfba76" stroke-width="1.8" stroke-dasharray="5 7"/>
  </g>
  <g fill="#051c26" stroke-width="1.2">
    <rect x="135" y="159" width="140" height="20" rx="10" stroke="#dfba76"/>
    <rect x="495" y="159" width="170" height="20" rx="10" stroke="#dfba76"/>
    <rect x="860" y="159" width="190" height="20" rx="10" stroke="#dfba76"/>
    <rect x="330" y="340" width="110" height="20" rx="10" stroke="#dfba76"/>
    <rect x="720" y="318" width="110" height="20" rx="10" stroke="#dfba76"/>
    <rect x="760" y="370" width="195" height="20" rx="10" stroke="#dfba76"/>
  </g>
  <g class="n"><text x="205" y="172.5">{lbl_deputy}</text><text x="580" y="172.5">{lbl_exec_m}</text><text x="955" y="172.5">{lbl_leg_a}</text><text x="385" y="353.5">{lbl_elects}</text><text x="775" y="331.5">{lbl_confirms}</text><text x="857.5" y="383.5">{lbl_rec}</text></g>
  <g transform="translate(580 87)" filter="url(#gco-sh)"><rect x="-170" y="-60" width="340" height="120" rx="22" fill="url(#gco-apex)" stroke="#dfba76" stroke-width="2.4"/><line x1="-148" y1="-58.5" x2="148" y2="-58.5" stroke="rgba(255,248,224,.35)" stroke-width="1"/><circle cy="-36" r="18" fill="#061c2e" stroke="#dfba76" stroke-width="1.2"/><path d="M-12-26h24M-9-26v-9h18v9M-5.5-35v-7h11v7M-2-42v-5h4v5" fill="url(#gco-gold)" stroke="#fff6d9" stroke-width=".8"/><text class="k" y="-4">{dic_k}</text><text class="t" y="21">{dic_t}</text><text class="b" y="42">{dic_b}</text></g>
  <g transform="translate(205 245)" filter="url(#gco-sh)"><rect x="-150" y="-50" width="300" height="100" rx="18" fill="url(#gco-teal)" stroke="#75c9d7" stroke-width="1.8"/><line x1="-132" y1="-48.5" x2="132" y2="-48.5" stroke="rgba(169,223,228,.3)" stroke-width="1"/><g transform="translate(-124 -24)" fill="none" stroke="#75c9d7" stroke-width="1.3"><polygon points="0,-9 8,-4.5 8,4.5 0,9 -8,4.5 -8,-4.5" fill="#07222b"/><line x1="0" y1="-5" x2="0" y2="5" stroke="#fff9e9" stroke-width="1.6"/></g><text class="k" y="-19">{ch_k}</text><text class="t" y="5">{ch_t}</text><text class="b" y="27">{ch_b}</text><text class="f" y="42">{ch_f}</text></g>
  <g transform="translate(580 245)" filter="url(#gco-sh)"><rect x="-150" y="-50" width="300" height="100" rx="18" fill="url(#gco-exec)" stroke="#70d2d1" stroke-width="2"/><line x1="-132" y1="-48.5" x2="132" y2="-48.5" stroke="rgba(169,223,228,.35)" stroke-width="1"/><g transform="translate(-124 -24)"><circle r="9" fill="#06262e" stroke="#70d2d1" stroke-width="1.2"/><polygon points="0,-6 2,-2 6,0 2,2 0,6 -2,2 -6,0 -2,-2" fill="#dfba76"/></g><text class="k" y="-19">{pr_k}</text><text class="t" y="5">{pr_t}</text><text class="b" y="27">{pr_b}</text><text class="f" y="42">{pr_f}</text></g>
  <g transform="translate(955 245)" filter="url(#gco-sh)"><rect x="-150" y="-50" width="300" height="100" rx="18" fill="url(#gco-amber)" stroke="#dfba76" stroke-width="1.8"/><line x1="-132" y1="-48.5" x2="132" y2="-48.5" stroke="rgba(255,246,217,.3)" stroke-width="1"/><g transform="translate(-124 -22)" fill="none" stroke="#dfba76"><path d="M-9 3 A9 9 0 0 1 9 3" stroke-width="2.2" stroke-dasharray="3 1.5"/><path d="M-5 3 A5 5 0 0 1 5 3" stroke="#70d2d1" stroke-width="2" stroke-dasharray="2.5 1.2"/></g><text class="k" y="-19" fill="#f3dba6">{pa_k}</text><text class="t" y="5">{pa_t}</text><text class="b" y="27">{pa_b}</text><text class="f" y="42">{pa_f}</text></g>
  <g transform="translate(580 378)" filter="url(#gco-sh)"><rect x="-150" y="-48" width="300" height="96" rx="18" fill="url(#gco-teal)" stroke="#70d2d1" stroke-width="1.9"/><line x1="-132" y1="-46.5" x2="132" y2="-46.5" stroke="rgba(169,223,228,.3)" stroke-width="1"/><g transform="translate(-124 -22)" fill="#70d2d1"><rect x="-6" y="-6" width="5" height="5" rx="1"/><rect x="1" y="-6" width="5" height="5" rx="1" fill="#dfba76"/><rect x="-6" y="1" width="5" height="5" rx="1" fill="#dfba76"/><rect x="1" y="1" width="5" height="5" rx="1"/></g><text class="k" y="-18">{mi_k}</text><text class="t" y="4">{mi_t}</text><text class="b" y="25">{mi_b}</text><text class="f" y="40">{mi_f}</text></g>
  <g transform="translate(205 455)" filter="url(#gco-sh)"><rect x="-150" y="-45" width="300" height="90" rx="17" fill="url(#gco-amber)" stroke="#d7b369" stroke-width="1.6"/><line x1="-132" y1="-43.5" x2="132" y2="-43.5" stroke="rgba(255,246,217,.25)" stroke-width="1"/><text class="k" y="-15" fill="#f3dba6">{co_k}</text><text class="t" y="5">{co_t}</text><text class="b" y="27">{co_b}</text><text class="f" y="42">{co_f}</text></g>
  <g transform="translate(955 455)" filter="url(#gco-sh)"><rect x="-150" y="-45" width="300" height="90" rx="17" fill="url(#gco-amber)" stroke="#d7b369" stroke-width="1.6"/><line x1="-132" y1="-43.5" x2="132" y2="-43.5" stroke="rgba(255,246,217,.25)" stroke-width="1"/><text class="k" y="-15" fill="#f3dba6">{se_k}</text><text class="t" y="5">{se_t}</text><text class="b" y="27">{se_b}</text><text class="f" y="42">{se_f}</text></g>
  <g transform="translate(580 510)" filter="url(#gco-sh)"><rect x="-150" y="-45" width="300" height="90" rx="18" fill="url(#gco-teal)" stroke="#70d2d1" stroke-width="1.7"/><line x1="-132" y1="-43.5" x2="132" y2="-43.5" stroke="rgba(169,223,228,.25)" stroke-width="1"/><text class="k" y="-15">{mp_k}</text><text class="b" y="7">{mp_b}</text><text class="f" y="28">{mp_f}</text></g>
  <g transform="translate(580 625)" filter="url(#gco-sh)"><rect x="-150" y="-40" width="300" height="80" rx="17" fill="url(#gco-violet)" stroke="#baa7eb" stroke-width="1.9"/><line x1="-132" y1="-38.5" x2="132" y2="-38.5" stroke="rgba(222,212,255,.3)" stroke-width="1"/><g transform="translate(-124 -16)" stroke="#dfba76" stroke-width="1.2" fill="none"><line x1="-7" y1="-2" x2="7" y2="-2"/><line x1="0" y1="-5" x2="0" y2="5"/><path d="M-9 3 L-7 -2 L-5 3 Z M5 3 L7 -2 L9 3 Z" fill="#dfba76"/></g><text class="k" y="-12" fill="#ded4ff">{sc_k}</text><text x="0" y="14"{sc_t_attr}>{sc_t}</text><text class="f" y="30">{sc_f}</text></g>
  <g transform="translate(915 625)" filter="url(#gco-sh)"><rect x="-150" y="-40" width="300" height="80" rx="17" fill="url(#gco-violet)" stroke="#a995df" stroke-width="1.5"/><line x1="-132" y1="-38.5" x2="132" y2="-38.5" stroke="rgba(222,212,255,.25)" stroke-width="1"/><text class="k" y="-12" fill="#ded4ff">{ju_k}</text><text class="b" y="11">{ju_b}</text><text class="f" y="28">{ju_f}</text></g>
</svg>"""


def update_leadership_page(file_path: Path, lang: str = "en") -> None:
    content = file_path.read_text(encoding="utf-8")

    ill_panel_en = """            <div class="ill-panel">
                <img class="ill" src="../icons/leadership/offices-en.svg" alt="Constitutional Office Chart of the Sovereign Nation of Waikiki" width="1160" height="520" />
                <div class="ill-caption">
                    <span>Constitutional structure of Waikiki: Delineation of powers across the Head of State, Dictator, President, Chancellor, Cabinet Ministers, Bicameral Parliament, and Independent Courts.</span>
                    <span>Separation of Powers · Checks and Balances</span>
                </div>
            </div>"""

    ill_panel_hu = """            <div class="ill-panel">
                <img class="ill" src="../icons/leadership/offices-hu.svg" alt="Waikiki Alkotmányos Államszervezeti Diagramja" width="1160" height="520" />
                <div class="ill-caption">
                    <span>Waikiki alkotmányos intézményrendszere: A hatalommegosztás rendszere az Államfő, a Diktátor, az Elnök, a Kancellár, a Kormány miniszterei, a Kétkamarás Parlament és a Független Bíróságok között.</span>
                    <span>Hatalommegosztás · Fékek és egyensúlyok</span>
                </div>
            </div>"""

    panel = ill_panel_hu if lang == "hu" else ill_panel_en

    if "icons/constitution/offices-" in content or "icons/leadership/offices-" in content:
        pattern = re.compile(r'<div class="ill-panel">\s*<img[^>]*icons/(?:constitution|leadership)/offices-[^>]*>.*?</div>\s*</div>', re.DOTALL)
        content = pattern.sub(panel.strip(), content)
    else:
        target = '<div class="section-link-wrapper"><a href="dynasty.html"'
        pos = content.find(target)
        if pos == -1:
            raise ValueError(f"Could not locate insertion point '{target}' in {file_path}")
        content = content[:pos] + panel.strip() + "\n            " + content[pos:]

    sys.path.insert(0, str(ROOT / "scripts"))
    from build_pages import format_and_remove_empty_lines

    formatted = format_and_remove_empty_lines(content)
    file_path.write_text(formatted, encoding="utf-8")
    print(f"Updated and formatted {file_path.relative_to(ROOT)}")


def main():
    print("Generating structural animated Constitutional Office SVGs...")
    for lang in ("en", "hu"):
        svg = build_offices_svg(lang)
        svg = "\n".join(line.strip() for line in svg.splitlines() if line.strip() and not line.strip().startswith("<!--"))
        out_file = OUT_DIR / f"offices-{lang}.svg"
        out_file.write_text(svg + "\n", encoding="utf-8")
        print(f"  Saved {out_file.relative_to(ROOT)} ({len(svg)/1024:.1f} KB)")

        gov_svg = build_governance_offices_svg(lang)
        gov_svg = "\n".join(line.strip() for line in gov_svg.splitlines() if line.strip() and not line.strip().startswith("<!--"))
        gov_file = GOV_DIR / f"constitutional-offices-{lang}.svg"
        gov_file.write_text(gov_svg + "\n", encoding="utf-8")
        print(f"  Saved {gov_file.relative_to(ROOT)} ({len(gov_svg)/1024:.1f} KB)")

    en_file = ROOT / "en" / "leadership.html"
    hu_file = ROOT / "hu" / "leadership.html"
    update_leadership_page(en_file, "en")
    update_leadership_page(hu_file, "hu")
    print("Constitutional Office SVGs successfully updated and linked into leadership pages!")


if __name__ == "__main__":
    main()
