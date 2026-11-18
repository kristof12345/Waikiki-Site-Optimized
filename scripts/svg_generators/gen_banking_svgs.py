#!/usr/bin/env python3
"""
Generate standalone SVG illustrations for banking-system.html.

Generates:
1. icons/banking/network-en.svg & network-hu.svg (1160x520) - Tripartite Financial Network
2. icons/banking/rates-en.svg & rates-hu.svg (1160x440) - Dual Benchmark Rates & Stability Corridor
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT_DIR = ROOT / "icons" / "banking"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def build_network_svg(locale: str) -> str:
    is_hu = locale == "hu"
    apex_title = "WAIKIKI NEMZETI BANKJA" if is_hu else "NATIONAL BANK OF WAIKIKI"
    apex_badge = "KIZÁRÓLAGOS KIBOCSÁTÓ" if is_hu else "EXCLUSIVE ISSUER"
    apex_badge_letter_spacing = "0.8" if is_hu else "1"

    p2_line1 = "KERESKEDELMI" if is_hu else "COMMERCIAL"
    p2_line2 = "BANKOK" if is_hu else "BANKS"

    p3_line1 = "BEFEKTETÉSI" if is_hu else "INVESTMENT"
    p3_line2 = "ALAPOK" if is_hu else "FUNDS"

    base_title = "UNIVERZÁLIS CBDC SZÁMLÁK" if is_hu else "UNIVERSAL CBDC ACCOUNTS"
    base_sub = "NAPI KAMATJÓVÁÍRÁS" if is_hu else "DAILY COMPOUNDED INTEREST"

    hud_left = "0%-OS INFLÁCIÓS CÉL" if is_hu else "0% INFLATION MANDATE"
    hud_left_spacing = "0.8" if is_hu else "1"
    hud_right = "100%-OS BETÉTBIZTOSÍTÁS" if is_hu else "100% DEPOSIT GUARANTEE"
    hud_right_spacing = "0.5" if is_hu else "0.6"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" class="ill" viewBox="0 0 1160 520">
    <defs>
        <clipPath id="bkn-clip1">
            <rect width="1160" height="520" rx="20" />
        </clipPath>
        <linearGradient id="bkn-bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#021014" />
            <stop offset="50%" stop-color="#041920" />
            <stop offset="100%" stop-color="#020c12" />
        </linearGradient>
        <radialGradient id="bkn-ambience" cx="50%" cy="28%" r="65%">
            <stop offset="0%" stop-color="#1A528F" stop-opacity="0.28" />
            <stop offset="50%" stop-color="#0a2d3a" stop-opacity="0.12" />
            <stop offset="100%" stop-color="#021014" stop-opacity="0" />
        </radialGradient>
        <radialGradient id="bkn-gold-glow" cx="50%" cy="26%" r="32%">
            <stop offset="0%" stop-color="#dfba76" stop-opacity="0.18" />
            <stop offset="100%" stop-color="#dfba76" stop-opacity="0" />
        </radialGradient>
        <linearGradient id="bkn-teal" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#1f63ad" />
            <stop offset="50%" stop-color="#103868" />
            <stop offset="100%" stop-color="#051933" />
        </linearGradient>
        <linearGradient id="bkn-gold" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#fff8e3" />
            <stop offset="35%" stop-color="#e5c384" />
            <stop offset="70%" stop-color="#c29a57" />
            <stop offset="100%" stop-color="#755019" />
        </linearGradient>
        <linearGradient id="bkn-gold-rim" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#fcedc7" />
            <stop offset="50%" stop-color="#c29a57" />
            <stop offset="100%" stop-color="#6b4915" />
        </linearGradient>
        <linearGradient id="bkn-card-bg" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#0d2f2c" />
            <stop offset="55%" stop-color="#071e1c" />
            <stop offset="100%" stop-color="#041312" />
        </linearGradient>
        <linearGradient id="bkn-card-hdr-blue" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#0c365c" stop-opacity="0.65" />
            <stop offset="100%" stop-color="#071e1c" stop-opacity="0" />
        </linearGradient>
        <linearGradient id="bkn-card-hdr-gold" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#4d3510" stop-opacity="0.55" />
            <stop offset="100%" stop-color="#071e1c" stop-opacity="0" />
        </linearGradient>
        <linearGradient id="bkn-pill" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#0a2826" />
            <stop offset="100%" stop-color="#041514" />
        </linearGradient>
        <linearGradient id="bkn-icon-blue" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#0d4a85" />
            <stop offset="100%" stop-color="#031c38" />
        </linearGradient>
        <linearGradient id="bkn-icon-gold" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#523912" />
            <stop offset="100%" stop-color="#211504" />
        </linearGradient>
        <filter id="bkn-shadow" x="-12%" y="-12%" width="124%" height="132%">
            <feDropShadow dx="0" dy="8" stdDeviation="7" flood-color="#000508" flood-opacity="0.65" />
        </filter>
        <style>
            @keyframes illPulse {{ 0% {{ transform: scale(0.6); opacity: 0.9; }} 70% {{ transform: scale(1.6); opacity: 0; }} 100% {{ opacity: 0; }} }}
            @keyframes illDash {{ to {{ stroke-dashoffset: -28; }} }}
            @keyframes illDashFast {{ to {{ stroke-dashoffset: -22; }} }}
            @keyframes illSpin {{ to {{ transform: rotate(360deg); }} }}
            .spin {{ transform-box: fill-box; transform-origin: center; animation: illSpin 6s linear infinite; }}
            .pulse {{ transform-box: fill-box; transform-origin: center; animation: illPulse 2.6s ease-out infinite; }}
            .pulse-slow {{ transform-box: fill-box; transform-origin: center; animation: illPulse 4s ease-out infinite; }}
            .dash {{ stroke-dasharray: 8 6; animation: illDash 2.4s linear infinite; }}
            .dash-fast {{ stroke-dasharray: 6 6; animation: illDashFast 1.4s linear infinite; }}
            text {{ font-family: "Manrope", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
            .currency-mark {{ font-family: "Fraunces", Georgia, serif; }}
        </style>
    </defs>
    <g clip-path="url(#bkn-clip1)">
        <!-- Deep Atmospheric Canvas & Telemetry Grid -->
        <rect width="1160" height="520" fill="url(#bkn-bg)" />
        <rect width="1160" height="520" fill="url(#bkn-ambience)" />
        <rect width="1160" height="520" fill="url(#bkn-gold-glow)" />
        <g fill="none" stroke="rgba(107, 164, 217, 0.06)" stroke-width="1">
            <circle cx="580" cy="138" r="115" />
            <circle cx="580" cy="138" r="220" stroke-dasharray="4 8" />
            <circle cx="580" cy="138" r="350" />
            <line x1="40" y1="138" x2="1120" y2="138" />
            <line x1="40" y1="336" x2="1120" y2="336" stroke-dasharray="3 7" />
            <line x1="580" y1="20" x2="580" y2="500" />
        </g>
        <!-- Corner Precision Reticles -->
        <g fill="none" stroke="#dfba76" stroke-width="1.4" opacity="0.4">
            <path d="M22 36 L22 20 L38 20" />
            <path d="M1138 36 L1138 20 L1122 20" />
            <path d="M22 484 L22 500 L38 500" />
            <path d="M1138 484 L1138 500 L1122 500" />
        </g>

        <!-- Currency Vector Flow Paths (Layered Conduit Rails + Animated Core) -->
        <!-- Central Bank to Commercial Banks Path -->
        <path d="M500 178 C 360 198, 270 228, 210 268" fill="none" stroke="rgba(223, 186, 118, 0.16)" stroke-width="8" stroke-linecap="round" />
        <path id="bkn-flow-comm" d="M500 178 C 360 198, 270 228, 210 268" fill="none" stroke="#dfba76" stroke-width="2.5" stroke-dasharray="8 6" class="dash" />
        <!-- Central Bank to Investment Funds Path -->
        <path d="M660 178 C 800 198, 890 228, 950 268" fill="none" stroke="rgba(223, 186, 118, 0.16)" stroke-width="8" stroke-linecap="round" />
        <path id="bkn-flow-inv" d="M660 178 C 800 198, 890 228, 950 268" fill="none" stroke="#dfba76" stroke-width="2.5" stroke-dasharray="8 6" class="dash" />
        <!-- Central Bank to Citizen Accounts Direct Path -->
        <path d="M580 250 L 580 388" fill="none" stroke="rgba(107, 164, 217, 0.18)" stroke-width="9" stroke-linecap="round" />
        <path id="bkn-flow-cit" d="M580 250 L 580 388" fill="none" stroke="#6BA4D9" stroke-width="3" stroke-dasharray="6 6" class="dash-fast" />
        <!-- Commercial Banks to Citizens Circulation -->
        <path d="M210 404 C 280 472, 380 464, 460 432" fill="none" stroke="rgba(26, 82, 143, 0.22)" stroke-width="6" stroke-linecap="round" />
        <path d="M210 404 C 280 472, 380 464, 460 432" fill="none" stroke="#3a7ec4" stroke-width="2" stroke-dasharray="5 6" opacity=".85" />
        <!-- Investment Funds to Corporations Circulation -->
        <path d="M950 404 C 880 472, 780 464, 700 432" fill="none" stroke="rgba(194, 154, 87, 0.18)" stroke-width="6" stroke-linecap="round" />
        <path d="M950 404 C 880 472, 780 464, 700 432" fill="none" stroke="#c29a57" stroke-width="2" stroke-dasharray="5 6" opacity=".85" />

        <!-- Conduit Terminal Sockets -->
        <circle cx="500" cy="178" r="4" fill="#041514" stroke="#dfba76" stroke-width="1.8" />
        <circle cx="660" cy="178" r="4" fill="#041514" stroke="#dfba76" stroke-width="1.8" />
        <circle cx="210" cy="268" r="4.5" fill="#041514" stroke="#dfba76" stroke-width="1.8" />
        <circle cx="950" cy="268" r="4.5" fill="#041514" stroke="#dfba76" stroke-width="1.8" />
        <circle cx="580" cy="388" r="4.5" fill="#041514" stroke="#6BA4D9" stroke-width="1.8" />

        <!-- Animated Currency Dots on Paths -->
        <circle r="4.5" fill="#fcedc7" stroke="#c29a57" stroke-width="1">
            <animateMotion dur="6s" repeatCount="indefinite">
                <mpath href="#bkn-flow-comm" />
            </animateMotion>
        </circle>
        <circle r="4.5" fill="#fcedc7" stroke="#c29a57" stroke-width="1">
            <animateMotion dur="6s" repeatCount="indefinite">
                <mpath href="#bkn-flow-inv" />
            </animateMotion>
        </circle>
        <circle r="5" fill="#a3d2ff" stroke="#1A528F" stroke-width="1">
            <animateMotion dur="4s" repeatCount="indefinite">
                <mpath href="#bkn-flow-cit" />
            </animateMotion>
        </circle>

        <!-- 1. APEX NODE: WAIKIKI NEMZETI BANKJA / NATIONAL BANK OF WAIKIKI -->
        <g transform="translate(580, 138)">
            <!-- Outer pulsing aura & precision dial ticks -->
            <circle class="pulse-slow" cx="0" cy="0" r="86" fill="none" stroke="rgba(223, 186, 118, 0.35)" stroke-width="1.5" />
            <circle cx="0" cy="0" r="79" fill="none" stroke="rgba(223, 186, 118, 0.25)" stroke-width="1" stroke-dasharray="2 6" />
            <!-- Main Vault Housing with Drop Shadow -->
            <circle cx="0" cy="0" r="72" fill="url(#bkn-teal)" stroke="url(#bkn-gold-rim)" stroke-width="2.8" filter="url(#bkn-shadow)" />
            <circle cx="0" cy="0" r="66" fill="none" stroke="rgba(252, 237, 199, 0.2)" stroke-width="1" />
            <!-- Rotating Vault Gear Teeth & Locking Bolts -->
            <g class="spin">
                <circle cx="0" cy="0" r="56" fill="none" stroke="url(#bkn-gold)" stroke-width="6.5" stroke-dasharray="14 12" />
                <circle cx="0" cy="0" r="50" fill="none" stroke="#6BA4D9" stroke-width="1.2" stroke-dasharray="4 18" />
            </g>
            <!-- Bank Vault Inner Chamber -->
            <circle cx="0" cy="0" r="45" fill="#021326" stroke="#dfba76" stroke-width="1.6" />
            <circle cx="0" cy="0" r="40" fill="none" stroke="rgba(107, 164, 217, 0.3)" stroke-width="1" stroke-dasharray="3 3" />
            <!-- Radial Vault Locking Spokes -->
            <g stroke="#c29a57" stroke-width="1.8" opacity="0.75">
                <line x1="-38" y1="0" x2="-28" y2="0" />
                <line x1="28" y1="0" x2="38" y2="0" />
                <line x1="0" y1="-38" x2="0" y2="-28" />
                <line x1="0" y1="28" x2="0" y2="38" />
                <line x1="-27" y1="-27" x2="-20" y2="-20" />
                <line x1="20" y1="-20" x2="27" y2="-27" />
                <line x1="-27" y1="27" x2="-20" y2="20" />
                <line x1="20" y1="20" x2="27" y2="27" />
            </g>
            <!-- National Gold Insignia Medallion -->
            <circle cx="0" cy="0" r="29" fill="url(#bkn-gold)" stroke="#fff8e3" stroke-width="1" />
            <circle cx="0" cy="0" r="25" fill="none" stroke="#755019" stroke-width="0.8" stroke-dasharray="2 2" />
            <!-- WUD Currency Emblem -->
            <text x="0" y="10" fill="#021326" class="currency-mark" font-size="28" font-weight="800" text-anchor="middle">₩</text>
            <!-- Badges -->
            <g filter="url(#bkn-shadow)">
                <rect x="-165" y="-96" width="330" height="32" rx="16" fill="url(#bkn-pill)" stroke="url(#bkn-gold-rim)" stroke-width="1.5" />
                <line x1="-145" y1="-95" x2="145" y2="-95" stroke="rgba(255, 248, 227, 0.25)" stroke-width="1" />
                <text x="0" y="-75" fill="#fcedc7" font-size="13.5" font-weight="800" text-anchor="middle" letter-spacing="1.2">{apex_title}</text>
            </g>
            <g filter="url(#bkn-shadow)">
                <rect x="-135" y="80" width="270" height="30" rx="15" fill="url(#bkn-pill)" stroke="#6BA4D9" stroke-width="1.5" />
                <line x1="-115" y1="81" x2="115" y2="81" stroke="rgba(163, 210, 255, 0.25)" stroke-width="1" />
                <text x="0" y="100" fill="#82bdf0" font-size="12.5" font-weight="800" text-anchor="middle" letter-spacing="{apex_badge_letter_spacing}">{apex_badge}</text>
            </g>
        </g>

        <!-- 2. PILLAR II: KERESKEDELMI BANKOK / COMMERCIAL BANKS (LEFT) -->
        <g transform="translate(210, 336)">
            <rect x="-150" y="-68" width="300" height="136" rx="16" fill="url(#bkn-card-bg)" stroke="#2368b5" stroke-width="2" filter="url(#bkn-shadow)" />
            <rect x="-148" y="-66" width="296" height="78" rx="14" fill="url(#bkn-card-hdr-blue)" />
            <line x1="-134" y1="-67" x2="134" y2="-67" stroke="rgba(130, 189, 240, 0.35)" stroke-width="1" />
            <!-- Architectural Classical Bank Portico & Shield Emblem -->
            <g transform="translate(-95, -15)">
                <circle cx="0" cy="0" r="30" fill="url(#bkn-icon-blue)" stroke="#6BA4D9" stroke-width="1.6" />
                <circle cx="0" cy="0" r="26" fill="none" stroke="rgba(107, 164, 217, 0.25)" stroke-width="0.8" />
                <!-- Classical Pediment (Triangle Roof) -->
                <polygon points="0,-19 -17,-9 17,-9" fill="url(#bkn-gold)" stroke="#755019" stroke-width="0.6" />
                <polygon points="0,-16 -12,-10.5 12,-10.5" fill="#031c38" />
                <circle cx="0" cy="-12.8" r="1.5" fill="#fcedc7" />
                <!-- Entablature Architrave -->
                <rect x="-15" y="-9" width="30" height="2.5" rx="0.5" fill="#dfba76" />
                <!-- 4 Fluted Ionic Columns -->
                <rect x="-13" y="-5.5" width="3.5" height="15" rx="0.6" fill="url(#bkn-gold)" />
                <rect x="-5.5" y="-5.5" width="3.5" height="15" rx="0.6" fill="url(#bkn-gold)" />
                <rect x="2" y="-5.5" width="3.5" height="15" rx="0.6" fill="url(#bkn-gold)" />
                <rect x="9.5" y="-5.5" width="3.5" height="15" rx="0.6" fill="url(#bkn-gold)" />
                <!-- Stepped Stylobate Foundation -->
                <rect x="-15" y="9.5" width="30" height="2.2" rx="0.5" fill="#dfba76" />
                <rect x="-17" y="12" width="34" height="2.5" rx="0.6" fill="#c29a57" />
                <!-- Mini Solvency Shield Badge Overlay at bottom-right of medallion -->
                <path d="M13 4 L21 6.5 L21 13.5 C21 18.5 13 22 13 22 C13 22 5 18.5 5 13.5 L5 6.5 Z" fill="#07223d" stroke="#fcedc7" stroke-width="1.1" />
                <path d="M10 13 L12.2 15.2 L16.5 10.5" fill="none" stroke="#2ecc71" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" />
            </g>
            <text x="-50" y="-23" fill="#fbf7f0" font-size="16" font-weight="800" letter-spacing="0.4">{p2_line1}</text>
            <text x="-50" y="0" fill="#fbf7f0" font-size="16" font-weight="800" letter-spacing="0.4">{p2_line2}</text>
            <line x1="-130" y1="18" x2="130" y2="18" stroke="rgba(107, 164, 217, 0.28)" stroke-width="1.2" />
            <rect x="-132" y="25" width="264" height="28" rx="8" fill="rgba(2, 14, 18, 0.55)" stroke="rgba(107, 164, 217, 0.15)" stroke-width="0.8" />
            <text x="0" y="44" fill="#d5ede9" font-size="13" font-weight="600" text-anchor="middle">ICB · Bank of Waikiki · NACB</text>
        </g>

        <!-- 3. PILLAR III: BEFEKTETÉSI ALAPOK / INVESTMENT FUNDS (RIGHT) -->
        <g transform="translate(950, 336)">
            <rect x="-150" y="-68" width="300" height="136" rx="16" fill="url(#bkn-card-bg)" stroke="#c29a57" stroke-width="2" filter="url(#bkn-shadow)" />
            <rect x="-148" y="-66" width="296" height="78" rx="14" fill="url(#bkn-card-hdr-gold)" />
            <line x1="-134" y1="-67" x2="134" y2="-67" stroke="rgba(252, 237, 199, 0.3)" stroke-width="1" />
            <!-- Capital Markets Candlestick Bars & Ascending Yield Curve Icon -->
            <g transform="translate(-95, -15)">
                <circle cx="0" cy="0" r="30" fill="url(#bkn-icon-gold)" stroke="#dfba76" stroke-width="1.6" />
                <circle cx="0" cy="0" r="26" fill="none" stroke="rgba(223, 186, 118, 0.25)" stroke-width="0.8" />
                <!-- Grid Reference Lines -->
                <line x1="-16" y1="12" x2="16" y2="12" stroke="rgba(252, 237, 199, 0.35)" stroke-width="1" />
                <line x1="-16" y1="0" x2="16" y2="0" stroke="rgba(252, 237, 199, 0.12)" stroke-width="0.8" stroke-dasharray="2 2" />
                <!-- Volume / Portfolio Allocation Bars -->
                <rect x="-14" y="4" width="5" height="8" rx="1" fill="#8b6520" />
                <rect x="-6" y="-1" width="5" height="13" rx="1" fill="#b38532" />
                <rect x="2" y="-6" width="5" height="18" rx="1" fill="#d4a953" />
                <rect x="10" y="-12" width="5" height="24" rx="1" fill="url(#bkn-gold)" />
                <!-- Ascending Trend Vector Curve -->
                <path d="M-14 -1 L-6 -7 L1 -4 L13 -16" fill="none" stroke="#fff8e3" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" />
                <polyline points="7,-16 13,-16 13,-10" fill="none" stroke="#fff8e3" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" />
            </g>
            <text x="-50" y="-23" fill="#fbf7f0" font-size="16" font-weight="800" letter-spacing="0.4">{p3_line1}</text>
            <text x="-50" y="0" fill="#fbf7f0" font-size="16" font-weight="800" letter-spacing="0.4">{p3_line2}</text>
            <line x1="-130" y1="18" x2="130" y2="18" stroke="rgba(223, 186, 118, 0.28)" stroke-width="1.2" />
            <rect x="-132" y="25" width="264" height="28" rx="8" fill="rgba(2, 14, 18, 0.55)" stroke="rgba(223, 186, 118, 0.15)" stroke-width="0.8" />
            <text x="0" y="44" fill="#d5ede9" font-size="12.5" font-weight="600" text-anchor="middle">Chease Investment Group · Walker Finance</text>
        </g>

        <!-- 4. BOTTOM BASE: CITIZEN AND ENTERPRISE DIRECT ACCOUNTS -->
        <g transform="translate(580, 430)">
            <rect x="-205" y="-42" width="410" height="84" rx="18" fill="url(#bkn-card-bg)" stroke="#6BA4D9" stroke-width="2.2" filter="url(#bkn-shadow)" />
            <rect x="-203" y="-40" width="406" height="42" rx="16" fill="url(#bkn-card-hdr-blue)" />
            <line x1="-185" y1="-41" x2="185" y2="-41" stroke="rgba(163, 210, 255, 0.35)" stroke-width="1" />
            <!-- Citizen & Digital Smart Card / EMV Identity Medallion -->
            <g transform="translate(-155, 0)">
                <circle cx="0" cy="0" r="26" fill="url(#bkn-icon-blue)" stroke="#6BA4D9" stroke-width="1.6" />
                <circle cx="0" cy="0" r="22" fill="none" stroke="rgba(107, 164, 217, 0.25)" stroke-width="0.8" />
                <!-- User profile silhouette with shoulders & collar detail -->
                <circle cx="-3" cy="-7" r="6.5" fill="#fbf7f0" />
                <path d="M-15 11 C-15 2.5 -10 -0.5 -3 -0.5 C4 -0.5 9 2.5 9 11 Z" fill="#fbf7f0" />
                <!-- Sovereign CBDC Smart Chip Badge -->
                <rect x="4" y="-3" width="12" height="10" rx="2" fill="url(#bkn-gold)" stroke="#031c38" stroke-width="1" />
                <line x1="4" y1="2" x2="16" y2="2" stroke="#755019" stroke-width="0.7" />
                <line x1="10" y1="-3" x2="10" y2="7" stroke="#755019" stroke-width="0.7" />
            </g>
            <text x="-115" y="-5" fill="#fbf7f0" font-size="16.5" font-weight="800" letter-spacing="0.3">{base_title}</text>
            <text x="-115" y="19" fill="#7fc0f7" font-size="13.5" font-weight="700" letter-spacing="0.8">{base_sub}</text>
        </g>

        <!-- Top HUD Policy Badges -->
        <g filter="url(#bkn-shadow)">
            <rect x="40" y="22" width="280" height="38" rx="19" fill="url(#bkn-pill)" stroke="#2368b5" stroke-width="1.5" />
            <line x1="60" y1="23" x2="300" y2="23" stroke="rgba(107, 164, 217, 0.25)" stroke-width="1" />
            <circle cx="64" cy="41" r="6" fill="#2ecc71" class="pulse" />
            <circle cx="64" cy="41" r="3.5" fill="#2ecc71" stroke="#a8e6cf" stroke-width="0.8" />
            <text x="82" y="46" fill="#fbf7f0" font-size="13.5" font-weight="800" letter-spacing="{hud_left_spacing}">{hud_left}</text>

            <rect x="840" y="22" width="280" height="38" rx="19" fill="url(#bkn-pill)" stroke="#c29a57" stroke-width="1.5" />
            <line x1="860" y1="23" x2="1100" y2="23" stroke="rgba(252, 237, 199, 0.25)" stroke-width="1" />
            <circle cx="864" cy="41" r="6" fill="#f5c46e" class="pulse" />
            <circle cx="864" cy="41" r="3.5" fill="#f5c46e" stroke="#fff8e3" stroke-width="0.8" />
            <text x="882" y="46" fill="#fbf7f0" font-size="13.5" font-weight="800" letter-spacing="{hud_right_spacing}">{hud_right}</text>
        </g>
    </g>
</svg>"""


def build_rates_svg(locale: str) -> str:
    is_hu = locale == "hu"
    gold_title = "NEMZETI ARANYFEDEZET" if is_hu else "NATIONAL GOLD ANCHOR"
    gold_tonnes = "4 000 TONNA ARANYTÖMB" if is_hu else "4,000 TONNES BULLION"
    gold_val = "ÉRTÉK: > 100 MILLIÁRD WUD" if is_hu else "VALUATION: > 100 BILLION WUD"
    gold_base = "100%-BAN FÜGGETLEN PÉNZALAP" if is_hu else "100% INDEPENDENT MONETARY BASE"

    target_title = "0%-OS RETROAKTÍV INFLÁCIÓS CÉL" if is_hu else "0% RETROACTIVE INFLATION TARGET"
    zero_val = "0,0%" if is_hu else "0.0%"
    target_box_title = "TÖBBMÉRÉSI RETROAKTÍV KORREKCIÓ" if is_hu else "MULTI-PERIOD RETROACTIVE CORRECTION"
    target_box_sub = (
        "Automatikusan kompenzáció a következő periódusokban"
        if is_hu
        else "Yearly variances fully offset over successive periods"
    )

    dep_title = "BETÉTI ALAPKAMAT" if is_hu else "DEPOSIT BASE RATE"
    dep_sub = "NAPI AUTOMATIKUS HOZAM" if is_hu else "DAILY AUTOMATIC YIELD"
    dep_line1 = (
        "Minden állampolgári CBDC számlára jóváírva"
        if is_hu
        else "Credited to 100% of Citizen CBDC Accounts"
    )
    dep_line2 = (
        "Zéró partnerkockázat · Teljes állami kezesség"
        if is_hu
        else "Zero Counterparty Risk · State Guarantee"
    )

    lend_title = "HITEL ALAPKAMAT" if is_hu else "LENDING BASE RATE"
    lend_sub = "5 ÉVES KÖZVETLEN VÁLLALATI HITEL" if is_hu else "5-YEAR DIRECT CORPORATE LOANS"
    lend_sub_size = "11.5" if is_hu else "12.5"
    lend_line1 = (
        "Min. 1 milliárd WUD stratégiai nagyvállalatoknak"
        if is_hu
        else "Min. 1 Billion WUD to National Champions"
    )
    lend_line2 = (
        "5 kategóriás ESG, szolvencia és innovációs mátrix"
        if is_hu
        else "5-Tier ESG, Solvency, and Innovation Matrix"
    )

    council_title = "MONETÁRIS TANÁCS RENDSZERE" if is_hu else "MONETARY COUNCIL REGIME"
    council_sub = (
        "HAVI LIKVIDITÁSI SZELEP · KÉSZPÉNZMENTES WUD"
        if is_hu
        else "MONTHLY LIQUIDITY VALVE · CASHLESS WUD"
    )

    dual_title = "KETTŐS TRANSZMISSZIÓS REFERENCIA" if is_hu else "DUAL TRANSMISSION BENCHMARKS"
    dual_sub = (
        "NAPI BETÉTI HOZAM + 5 ÉVES FEJLESZTÉSI HITEL"
        if is_hu
        else "DAILY YIELD + 5-YR DEVELOPMENT LOANS"
    )

    def render_ingot(x: int, y: int, cls: str = "") -> str:
        c_attr = f' class="{cls}"' if cls else ""
        return (
            f'<g transform="translate({x}, {y})"{c_attr}>'
            f'<polygon points="3,0 33,0 36,18 0,18" fill="url(#bkr-gold-bar)" stroke="#5c4010" stroke-width="0.9" stroke-linejoin="round" />'
            f'<polygon points="5,2.5 31,2.5 32.8,14.5 3.2,14.5" fill="url(#bkr-gold-face)" stroke="rgba(255, 248, 224, 0.45)" stroke-width="0.5" />'
            f'<line x1="12" y1="8.5" x2="24" y2="8.5" stroke="rgba(105, 75, 21, 0.55)" stroke-width="1.1" stroke-linecap="round" />'
            f'</g>'
        )

    ingots_markup = "\n            ".join([
        render_ingot(-80, 15),
        render_ingot(-40, 15),
        render_ingot(4, 15),
        render_ingot(44, 15),
        render_ingot(-60, -5),
        render_ingot(-18, -5),
        render_ingot(24, -5),
        render_ingot(-40, -25),
        render_ingot(4, -25),
        render_ingot(-18, -45, "glow"),
    ])

    return f"""<svg xmlns="http://www.w3.org/2000/svg" class="ill" viewBox="0 0 1160 440">
    <defs>
        <clipPath id="bkr-clip">
            <rect width="1160" height="440" rx="20" />
        </clipPath>
        <linearGradient id="bkr-bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#021014" />
            <stop offset="50%" stop-color="#041920" />
            <stop offset="100%" stop-color="#020c12" />
        </linearGradient>
        <radialGradient id="bkr-ambience" cx="50%" cy="38%" r="65%">
            <stop offset="0%" stop-color="#1A528F" stop-opacity="0.24" />
            <stop offset="55%" stop-color="#092b29" stop-opacity="0.1" />
            <stop offset="100%" stop-color="#021014" stop-opacity="0" />
        </radialGradient>
        <linearGradient id="bkr-gold-bar" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#fff6dc" />
            <stop offset="30%" stop-color="#e5c382" />
            <stop offset="70%" stop-color="#b88937" />
            <stop offset="100%" stop-color="#614411" />
        </linearGradient>
        <linearGradient id="bkr-gold-face" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#fbe6b2" />
            <stop offset="50%" stop-color="#d4a955" />
            <stop offset="100%" stop-color="#9e7327" />
        </linearGradient>
        <linearGradient id="bkr-panel-bg" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#0b2a28" />
            <stop offset="60%" stop-color="#061c1b" />
            <stop offset="100%" stop-color="#031211" />
        </linearGradient>
        <linearGradient id="bkr-hdr-gold" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#38290e" stop-opacity="0.7" />
            <stop offset="50%" stop-color="#123633" stop-opacity="0.8" />
            <stop offset="100%" stop-color="#38290e" stop-opacity="0.7" />
        </linearGradient>
        <linearGradient id="bkr-hdr-blue" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#0b2f52" stop-opacity="0.85" />
            <stop offset="50%" stop-color="#103d42" stop-opacity="0.9" />
            <stop offset="100%" stop-color="#0b2f52" stop-opacity="0.85" />
        </linearGradient>
        <linearGradient id="bkr-corridor-glow" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="rgba(46, 204, 113, 0.16)" />
            <stop offset="50%" stop-color="rgba(107, 164, 217, 0.28)" />
            <stop offset="100%" stop-color="rgba(46, 204, 113, 0.16)" />
        </linearGradient>
        <linearGradient id="bkr-subbox" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#061f1e" />
            <stop offset="100%" stop-color="#031110" />
        </linearGradient>
        <filter id="bkr-shadow" x="-12%" y="-12%" width="124%" height="132%">
            <feDropShadow dx="0" dy="8" stdDeviation="7" flood-color="#000508" flood-opacity="0.65" />
        </filter>
        <style>
            @keyframes illPulse {{ 0% {{ transform: scale(0.6); opacity: 0.9; }} 70% {{ transform: scale(1.6); opacity: 0; }} 100% {{ opacity: 0; }} }}
            @keyframes illDash {{ to {{ stroke-dashoffset: -28; }} }}
            @keyframes illGlow {{ from {{ opacity: 0.65; filter: drop-shadow(0 0 2px #dfba76); }} to {{ opacity: 1; filter: drop-shadow(0 0 8px #dfba76); }} }}
            @keyframes illCorridorPulse {{ 0% {{ opacity: 0.35; }} 100% {{ opacity: 0.7; }} }}
            .pulse {{ transform-box: fill-box; transform-origin: center; animation: illPulse 2.6s ease-out infinite; }}
            .dash {{ stroke-dasharray: 6 8; animation: illDash 2.4s linear infinite; }}
            .dash-gold {{ stroke-dasharray: 6 8; animation: illDash 2s linear infinite; }}
            .glow {{ animation: illGlow 3s ease-in-out infinite alternate; }}
            .corridor-pulse {{ animation: illCorridorPulse 4s ease-in-out infinite alternate; }}
            text {{ font-family: "Manrope", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
        </style>
    </defs>
    <g clip-path="url(#bkr-clip)">
        <!-- Deep Canvas & Telemetry Grid -->
        <rect width="1160" height="440" fill="url(#bkr-bg)" />
        <rect width="1160" height="440" fill="url(#bkr-ambience)" />
        <g fill="none" stroke="rgba(107, 164, 217, 0.05)" stroke-width="1">
            <line x1="30" y1="88" x2="1130" y2="88" />
            <line x1="30" y1="168" x2="1130" y2="168" />
            <line x1="30" y1="248" x2="1130" y2="248" />
            <line x1="30" y1="330" x2="1130" y2="330" />
            <line x1="185" y1="20" x2="185" y2="420" />
            <line x1="590" y1="20" x2="590" y2="420" />
            <line x1="975" y1="20" x2="975" y2="420" />
        </g>

        <!-- Conduit Connections Between Panels (Layered Backing + Dashed Core + Socket Nodes) -->
        <g>
            <path d="M330 108 L 364 108 L 364 142 L 398 142" fill="none" stroke="rgba(223, 186, 118, 0.16)" stroke-width="7" stroke-linejoin="round" />
            <path d="M330 108 L 364 108 L 364 142 L 398 142" fill="none" stroke="#dfba76" stroke-width="2.5" class="dash-gold" />
            <circle cx="330" cy="108" r="3.8" fill="#041615" stroke="#dfba76" stroke-width="1.6" />
            <circle cx="398" cy="142" r="3.8" fill="#041615" stroke="#dfba76" stroke-width="1.6" />

            <path d="M330 228 L 364 228 L 364 194 L 398 194" fill="none" stroke="rgba(107, 164, 217, 0.16)" stroke-width="7" stroke-linejoin="round" />
            <path d="M330 228 L 364 228 L 364 194 L 398 194" fill="none" stroke="#6BA4D9" stroke-width="2" class="dash" />
            <circle cx="330" cy="228" r="3.8" fill="#041615" stroke="#6BA4D9" stroke-width="1.6" />
            <circle cx="398" cy="194" r="3.8" fill="#041615" stroke="#6BA4D9" stroke-width="1.6" />
        </g>
        <g>
            <path d="M782 122 L 801 122 L 801 105 L 820 105" fill="none" stroke="rgba(46, 204, 113, 0.16)" stroke-width="7" stroke-linejoin="round" />
            <path d="M782 122 L 801 122 L 801 105 L 820 105" fill="none" stroke="#2ecc71" stroke-width="2.5" class="dash" />
            <circle cx="782" cy="122" r="3.8" fill="#041615" stroke="#2ecc71" stroke-width="1.6" />
            <circle cx="820" cy="105" r="3.8" fill="#041615" stroke="#2ecc71" stroke-width="1.6" />

            <path d="M782 214 L 801 214 L 801 231 L 820 231" fill="none" stroke="rgba(223, 186, 118, 0.16)" stroke-width="7" stroke-linejoin="round" />
            <path d="M782 214 L 801 214 L 801 231 L 820 231" fill="none" stroke="#dfba76" stroke-width="2.5" class="dash-gold" />
            <circle cx="782" cy="214" r="3.8" fill="#041615" stroke="#dfba76" stroke-width="1.6" />
            <circle cx="820" cy="231" r="3.8" fill="#041615" stroke="#dfba76" stroke-width="1.6" />
        </g>

        <!-- LEFT PANEL: NATIONAL GOLD ANCHOR -->
        <g transform="translate(185, 168)">
            <rect x="-145" y="-128" width="290" height="256" rx="16" fill="url(#bkr-panel-bg)" stroke="#dfba76" stroke-width="2" filter="url(#bkr-shadow)" />
            <rect x="-143" y="-126" width="286" height="36" rx="14" fill="url(#bkr-hdr-gold)" />
            <line x1="-130" y1="-90" x2="130" y2="-90" stroke="rgba(223, 186, 118, 0.25)" stroke-width="1" />
            <text x="0" y="-104" fill="#fcedc7" font-size="14.5" font-weight="800" text-anchor="middle" letter-spacing="1.2">{gold_title}</text>
            <!-- Vault Plinth & Beveled 3D Trapezoidal Bullion Ingots -->
            <g transform="translate(0, -25)">
                <ellipse cx="0" cy="34" rx="95" ry="6" fill="rgba(0, 0, 0, 0.45)" />
                <rect x="-92" y="32" width="184" height="3.5" rx="1.5" fill="#755019" stroke="#dfba76" stroke-width="0.5" />
                {ingots_markup}
            </g>
            <rect x="-135" y="24" width="270" height="30" rx="8" fill="url(#bkr-subbox)" stroke="rgba(223, 186, 118, 0.4)" stroke-width="1.2" />
            <text x="0" y="44" fill="#fcedc7" font-size="12" font-weight="800" text-anchor="middle" letter-spacing="0.5">{gold_tonnes}</text>
            <text x="0" y="78" fill="#7fc0f7" font-size="14.5" font-weight="800" text-anchor="middle">{gold_val}</text>
            <text x="0" y="102" fill="#dfba76" font-size="13.5" font-weight="700" text-anchor="middle">{gold_base}</text>
        </g>

        <!-- CENTER PANEL: 0% RETROACTIVE INFLATION TARGET -->
        <g transform="translate(590, 168)">
            <rect x="-192" y="-128" width="384" height="256" rx="16" fill="url(#bkr-panel-bg)" stroke="#2368b5" stroke-width="2" filter="url(#bkr-shadow)" />
            <rect x="-190" y="-126" width="380" height="36" rx="14" fill="url(#bkr-hdr-blue)" />
            <line x1="-175" y1="-90" x2="175" y2="-90" stroke="rgba(107, 164, 217, 0.25)" stroke-width="1" />
            <text x="0" y="-104" fill="#fcedc7" font-size="14.5" font-weight="800" text-anchor="middle" letter-spacing="1.2">{target_title}</text>

            <!-- Stability Corridor Chart Area -->
            <rect x="-152" y="-48" width="298" height="78" rx="6" fill="rgba(2, 12, 16, 0.55)" stroke="rgba(107, 164, 217, 0.15)" stroke-width="0.8" />
            <rect x="-145" y="-36" width="290" height="56" fill="url(#bkr-corridor-glow)" class="corridor-pulse" />
            <!-- Vertical Time Grid Ticks (2008 to 2024) -->
            <g stroke="rgba(107, 164, 217, 0.16)" stroke-width="1" stroke-dasharray="2 3">
                <line x1="-140" y1="-44" x2="-140" y2="26" />
                <line x1="-70" y1="-44" x2="-70" y2="26" />
                <line x1="0" y1="-44" x2="0" y2="26" />
                <line x1="70" y1="-44" x2="70" y2="26" />
                <line x1="140" y1="-44" x2="140" y2="26" />
            </g>
            <!-- Corridor Threshold Lines -->
            <line x1="-145" y1="-8" x2="145" y2="-8" stroke="#dfba76" stroke-width="2" stroke-dasharray="6 4" />
            <text x="152" y="-4" fill="#dfba76" font-size="12.5" font-weight="800">{zero_val}</text>
            <line x1="-145" y1="-36" x2="145" y2="-36" stroke="rgba(107, 164, 217, 0.65)" stroke-width="1.3" />
            <text x="152" y="-32" fill="#7fc0f7" font-size="12" font-weight="700">+1.0%</text>
            <line x1="-145" y1="20" x2="145" y2="20" stroke="rgba(107, 164, 217, 0.65)" stroke-width="1.3" />
            <text x="152" y="24" fill="#7fc0f7" font-size="12" font-weight="700">-1.0%</text>

            <!-- Retroactive Offset Shaded Variance Lobes & Smooth Curve -->
            <path d="M-140 5 C -110 -24, -85 14, -50 -18 C -20 -30, 10 8, 40 -4 C 70 -16, 110 0, 140 -8 L 140 -8 L -140 -8 Z" fill="rgba(46, 204, 113, 0.14)" />
            <path d="M-140 5 C -110 -24, -85 14, -50 -18 C -20 -30, 10 8, 40 -4 C 70 -16, 110 0, 140 -8" fill="none" stroke="rgba(46, 204, 113, 0.3)" stroke-width="5.5" stroke-linecap="round" />
            <path d="M-140 5 C -110 -24, -85 14, -50 -18 C -20 -30, 10 8, 40 -4 C 70 -16, 110 0, 140 -8" fill="none" stroke="#2ecc71" stroke-width="2.6" stroke-linecap="round" />
            <g>
                <circle cx="-50" cy="-18" r="5" fill="#dfba76" class="pulse" />
                <circle cx="-50" cy="-18" r="3.5" fill="#fff8e3" stroke="#dfba76" stroke-width="1.5" />
                <circle cx="10" cy="8" r="5" fill="#6BA4D9" class="pulse" style="animation-delay: 0.8s;" />
                <circle cx="10" cy="8" r="3.5" fill="#e3f2fd" stroke="#6BA4D9" stroke-width="1.5" />
                <circle cx="70" cy="-16" r="5" fill="#dfba76" class="pulse" style="animation-delay: 1.6s;" />
                <circle cx="70" cy="-16" r="3.5" fill="#fff8e3" stroke="#dfba76" stroke-width="1.5" />
                <circle cx="140" cy="-8" r="5.5" fill="#2ecc71" class="pulse" />
                <circle cx="140" cy="-8" r="3.8" fill="#e8f8f0" stroke="#2ecc71" stroke-width="1.5" />
            </g>
            <text x="-140" y="45" fill="#bedbd6" font-size="12.5" font-weight="700" text-anchor="middle">2008</text>
            <text x="-70" y="45" fill="#bedbd6" font-size="12.5" font-weight="700" text-anchor="middle">2012</text>
            <text x="0" y="45" fill="#bedbd6" font-size="12.5" font-weight="700" text-anchor="middle">2016</text>
            <text x="70" y="45" fill="#bedbd6" font-size="12.5" font-weight="700" text-anchor="middle">2020</text>
            <text x="140" y="45" fill="#bedbd6" font-size="12.5" font-weight="700" text-anchor="middle">2024</text>
            <rect x="-182" y="60" width="364" height="54" rx="8" fill="url(#bkr-subbox)" stroke="rgba(107, 164, 217, 0.3)" stroke-width="1.2" />
            <text x="0" y="80" fill="#fcedc7" font-size="13" font-weight="800" text-anchor="middle" letter-spacing="0.5">{target_box_title}</text>
            <text x="0" y="100" fill="#7fc0f7" font-size="12" font-weight="600" text-anchor="middle">{target_box_sub}</text>
        </g>

        <!-- RIGHT PANEL: DUAL BENCHMARKS (DEPOSIT & LENDING BASE RATES) -->
        <g transform="translate(975, 168)">
            <!-- Upper Card: Deposit Base Rate -->
            <g transform="translate(0, -63)">
                <rect x="-155" y="-55" width="310" height="110" rx="14" fill="url(#bkr-panel-bg)" stroke="#2ecc71" stroke-width="2" filter="url(#bkr-shadow)" />
                <line x1="-140" y1="-54" x2="140" y2="-54" stroke="rgba(168, 230, 207, 0.35)" stroke-width="1" />
                <g transform="translate(-115, -20)">
                    <circle cx="0" cy="0" r="22" fill="#07332c" stroke="#2ecc71" stroke-width="1.6" />
                    <circle cx="0" cy="0" r="18" fill="none" stroke="rgba(46, 204, 113, 0.3)" stroke-width="0.8" stroke-dasharray="3 2" />
                    <text x="0" y="7" fill="#2ecc71" font-size="19" font-weight="800" text-anchor="middle">%</text>
                </g>
                <text x="-80" y="-24" fill="#fbf7f0" font-size="15" font-weight="800">{dep_title}</text>
                <text x="-80" y="-6" fill="#2ecc71" font-size="12.5" font-weight="700">{dep_sub}</text>
                <line x1="-135" y1="10" x2="135" y2="10" stroke="rgba(107, 164, 217, 0.25)" stroke-width="1" />
                <text x="0" y="27" fill="#d5ede9" font-size="12.5" font-weight="600" text-anchor="middle">{dep_line1}</text>
                <text x="0" y="44" fill="#fcedc7" font-size="12" font-weight="700" text-anchor="middle">{dep_line2}</text>
            </g>
            <!-- Lower Card: Lending Base Rate -->
            <g transform="translate(0, 63)">
                <rect x="-155" y="-55" width="310" height="110" rx="14" fill="url(#bkr-panel-bg)" stroke="#dfba76" stroke-width="2" filter="url(#bkr-shadow)" />
                <line x1="-140" y1="-54" x2="140" y2="-54" stroke="rgba(252, 237, 199, 0.3)" stroke-width="1" />
                <!-- Detailed Corporate Headquarters & Enterprise Charter Icon -->
                <g transform="translate(-115, -20)">
                    <circle cx="0" cy="0" r="22" fill="#2e200a" stroke="#dfba76" stroke-width="1.6" />
                    <circle cx="0" cy="0" r="18" fill="none" stroke="rgba(223, 186, 118, 0.25)" stroke-width="0.8" />
                    <!-- Center Corporate Tower & Side Wing -->
                    <rect x="-8" y="-11" width="11" height="21" rx="1" fill="#171004" stroke="#dfba76" stroke-width="1.3" />
                    <rect x="3" y="-4" width="6" height="14" rx="0.8" fill="#171004" stroke="#c29a57" stroke-width="1.1" />
                    <!-- Illuminated Office Windows -->
                    <line x1="-4.5" y1="-7" x2="-0.5" y2="-7" stroke="#fcedc7" stroke-width="1.3" />
                    <line x1="-4.5" y1="-3" x2="-0.5" y2="-3" stroke="#fcedc7" stroke-width="1.3" />
                    <line x1="-4.5" y1="1" x2="-0.5" y2="1" stroke="#fcedc7" stroke-width="1.3" />
                    <line x1="-4.5" y1="5" x2="-0.5" y2="5" stroke="#fcedc7" stroke-width="1.3" />
                    <line x1="-11" y1="10" x2="11" y2="10" stroke="#dfba76" stroke-width="1.3" />
                </g>
                <text x="-80" y="-24" fill="#fbf7f0" font-size="15" font-weight="800">{lend_title}</text>
                <text x="-80" y="-6" fill="#dfba76" font-size="{lend_sub_size}" font-weight="700">{lend_sub}</text>
                <line x1="-135" y1="10" x2="135" y2="10" stroke="rgba(223, 186, 118, 0.25)" stroke-width="1" />
                <text x="0" y="27" fill="#d5ede9" font-size="12.5" font-weight="600" text-anchor="middle">{lend_line1}</text>
                <text x="0" y="44" fill="#fcedc7" font-size="12" font-weight="700" text-anchor="middle">{lend_line2}</text>
            </g>
        </g>

        <!-- Bottom Policy Telemetry Bars -->
        <g filter="url(#bkr-shadow)">
            <rect x="40" y="348" width="380" height="52" rx="12" fill="url(#bkr-subbox)" stroke="rgba(223, 186, 118, 0.45)" stroke-width="1.4" />
            <circle cx="54" cy="366" r="3.5" fill="#f5c46e" />
            <text x="66" y="371" fill="#f5c46e" font-size="14" font-weight="800" letter-spacing="1">{council_title}</text>
            <text x="66" y="389" fill="#bedbd6" font-size="12.5" font-weight="600">{council_sub}</text>
        </g>
        <g filter="url(#bkr-shadow)">
            <rect x="740" y="348" width="380" height="52" rx="12" fill="url(#bkr-subbox)" stroke="rgba(107, 164, 217, 0.45)" stroke-width="1.4" />
            <circle cx="1106" cy="366" r="3.5" fill="#7fc0f7" />
            <text x="1094" y="371" fill="#7fc0f7" font-size="14" font-weight="800" letter-spacing="1" text-anchor="end">{dual_title}</text>
            <text x="1094" y="389" fill="#bedbd6" font-size="12.5" font-weight="600" text-anchor="end">{dual_sub}</text>
        </g>
    </g>
</svg>"""


def main():
    files = {
        "network-hu.svg": build_network_svg("hu"),
        "network-en.svg": build_network_svg("en"),
        "rates-hu.svg": build_rates_svg("hu"),
        "rates-en.svg": build_rates_svg("en"),
    }
    for filename, content in files.items():
        target = OUT_DIR / filename
        compact = "\n".join(line.strip() for line in content.splitlines() if line.strip() and not line.strip().startswith("<!--"))
        target.write_text(compact + "\n", encoding="utf-8")
        print(f"Generated {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
