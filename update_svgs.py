from html import escape
from pathlib import Path

DIST_DIR = Path("dist")


def get_palette(dark: bool) -> dict[str, str]:
    if dark:
        return {
            "bg1": "#090F1E",
            "bg2": "#050914",
            "surface": "#0F172A",
            "surface_hi": "#162038",
            "panel_left_1": "#0B1933",
            "panel_left_2": "#0E1E3F",
            "border": "#1E293B",
            "border_hi": "#334155",
            "ac1": "#38BDF8",   # Flutter Sky
            "ac2": "#818CF8",   # Indigo
            "ac3": "#10B981",   # Emerald
            "ac4": "#F59E0B",   # Amber
            "title": "#F8FAFC",
            "text": "#E2E8F0",
            "muted": "#94A3B8",
            "pill_bg": "#111C33",
        }
    return {
        "bg1": "#FFFFFF",
        "bg2": "#F8FAFC",
        "surface": "#FFFFFF",
        "surface_hi": "#F1F5F9",
        "panel_left_1": "#0B1528",  # High-contrast deep Flutter navy left showcase even in light mode
        "panel_left_2": "#122447",
        "border": "#CBD5E1",
        "border_hi": "#94A3B8",
        "ac1": "#0284C7",   # Deep Flutter Sky
        "ac2": "#4F46E5",   # Deep Indigo
        "ac3": "#059669",   # Emerald
        "ac4": "#D97706",   # Amber
        "title": "#0F172A",
        "text": "#1E293B",
        "muted": "#475569",
        "pill_bg": "#EFF6FF",
    }


def build_hero_svg(dark: bool) -> str:
    p = get_palette(dark)
    pills = ["Flutter", "Dart", "Clean Architecture", "BLoC / Cubit", "Firebase", "REST APIs"]
    pill_svg = []
    px = 382
    for label in pills:
        pw = max(62, len(label) * 7.6 + 22)
        pill_svg.append(
            f'<rect x="{px}" y="294" width="{pw:.1f}" height="28" rx="7" fill="{p["pill_bg"]}" stroke="{p["border"]}" stroke-width="1"/>'
            f'<text x="{px + pw/2:.1f}" y="312" text-anchor="middle" class="pill-txt">{escape(label)}</text>'
        )
        px += pw + 8

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="356" viewBox="0 0 1000 356" role="img" aria-label="Ebram Wagdy Samy — Flutter Mobile Developer">
<defs>
  <linearGradient id="cardBg" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{p['bg1']}"/>
    <stop offset="100%" stop-color="{p['bg2']}"/>
  </linearGradient>
  <linearGradient id="leftShowcase" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{p['panel_left_1']}"/>
    <stop offset="100%" stop-color="{p['panel_left_2']}"/>
  </linearGradient>
  <linearGradient id="flutterGrad" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#38BDF8"/>
    <stop offset="100%" stop-color="#818CF8"/>
  </linearGradient>
  <pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1" fill="#38BDF8" opacity="0.12"/>
  </pattern>
  <clipPath id="outerClip">
    <rect x="1" y="1" width="998" height="354" rx="16"/>
  </clipPath>
  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
    .badge-txt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; font-weight: 700; letter-spacing: 1.4px; fill: {p['ac1']}; }}
    .hero-name {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 36px; font-weight: 800; letter-spacing: -0.8px; fill: {p['title']}; }}
    .hero-sub {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 15px; font-weight: 500; fill: {p['muted']}; }}
    .stat-num {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 24px; font-weight: 800; fill: {p['title']}; }}
    .stat-lbl {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 12px; font-weight: 600; fill: {p['muted']}; }}
    .pill-txt {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 11.5px; font-weight: 600; fill: {p['text']}; }}
    .ui-hdr {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10px; font-weight: 700; letter-spacing: 1.2px; fill: #38BDF8; }}
    .ui-txt {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 11px; font-weight: 600; fill: #E2E8F0; }}
    .ui-sub {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 9.5px; fill: #94A3B8; }}
  </style>
</defs>

<g clip-path="url(#outerClip)">
  <!-- Main Canvas -->
  <rect width="1000" height="356" fill="url(#cardBg)"/>

  <!-- LEFT DARK FLUTTER SHOWCASE PANEL (No duplicate avatar!) -->
  <rect x="0" y="0" width="346" height="356" fill="url(#leftShowcase)"/>
  <rect x="0" y="0" width="346" height="356" fill="url(#dots)"/>
  <circle cx="290" cy="40" r="120" fill="#38BDF8" opacity="0.1"/>
  <circle cx="40" cy="320" r="110" fill="#818CF8" opacity="0.1"/>

  <!-- Stylized Flutter Mobile App Wireframe -->
  <rect x="78" y="34" width="190" height="288" rx="22" fill="#070E1C" stroke="#334155" stroke-width="2"/>
  <rect x="143" y="44" width="60" height="5" rx="2.5" fill="#1E293B"/>

  <!-- App Header inside Phone -->
  <rect x="94" y="64" width="158" height="44" rx="10" fill="#111F3A" stroke="#1E3A5F" stroke-width="1"/>
  <circle cx="114" cy="86" r="10" fill="url(#flutterGrad)"/>
  <path d="M 111 86 L 116 81 L 118 83 L 113 88 Z M 113 88 L 116 85 L 119 88 L 116 91 Z" fill="#FFFFFF"/>
  <text x="132" y="83" class="ui-txt">Flutter Architecture</text>
  <text x="132" y="96" class="ui-sub">Android · iOS · 60fps</text>

  <!-- Reactive BLoC Card inside Phone -->
  <rect x="94" y="120" width="158" height="62" rx="10" fill="#0F1C36" stroke="#1E293B" stroke-width="1"/>
  <text x="106" y="138" class="ui-hdr">STATE STREAM</text>
  <circle cx="234" cy="134" r="3.5" fill="#10B981">
    <animate attributeName="opacity" values="1;0.3;1" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <rect x="106" y="148" width="134" height="7" rx="3.5" fill="#1E293B"/>
  <rect x="106" y="148" width="96" height="7" rx="3.5" fill="url(#flutterGrad)"/>
  <text x="106" y="170" class="ui-sub">Clean Arch · BLoC · GetIt</text>

  <!-- Mini Telemetry Sparkline inside Phone -->
  <rect x="94" y="194" width="158" height="68" rx="10" fill="#0F1C36" stroke="#1E293B" stroke-width="1"/>
  <text x="106" y="212" class="ui-hdr">FIREBASE + IOT</text>
  <path d="M 106 244 Q 130 222, 152 236 T 198 226 T 240 230" fill="none" stroke="#10B981" stroke-width="2" stroke-linecap="round"/>
  <circle cx="240" cy="230" r="3.5" fill="#38BDF8"/>

  <!-- Bottom Phone Nav Pills -->
  <rect x="94" y="274" width="74" height="28" rx="8" fill="#16284A"/>
  <text x="131" y="292" text-anchor="middle" class="ui-sub" fill="#38BDF8">DART 3.x</text>
  <rect x="178" y="274" width="74" height="28" rx="8" fill="#16284A"/>
  <text x="215" y="292" text-anchor="middle" class="ui-sub" fill="#818CF8">CLEAN UI</text>

  <!-- RIGHT EDITORIAL CONTENT -->
  <!-- Top Eyebrow & Location -->
  <circle cx="388" cy="48" r="4" fill="{p['ac3']}">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <text x="400" y="52" class="badge-txt">FLUTTER MOBILE DEVELOPER  ·  CAIRO, EGYPT</text>

  <!-- Display Name & Pitch -->
  <text x="382" y="102" class="hero-name">Ebram Wagdy Samy</text>
  <text x="382" y="133" class="hero-sub">Architecting production cross-platform mobile apps with Clean Architecture,</text>
  <text x="382" y="155" class="hero-sub">BLoC state management, Firebase, and real-time IoT integrations.</text>

  <!-- Divider -->
  <line x1="382" y1="180" x2="964" y2="180" stroke="{p['border']}" stroke-width="1"/>

  <!-- 3 High-Impact Stat Blocks -->
  <g>
    <rect x="382" y="198" width="182" height="74" rx="10" fill="{p['surface_hi']}" stroke="{p['border']}" stroke-width="1"/>
    <rect x="382" y="210" width="3.5" height="50" rx="1.75" fill="{p['ac1']}"/>
    <text x="398" y="232" class="stat-num">5+ Apps</text>
    <text x="398" y="254" class="stat-lbl">Flutter Production &amp; Training</text>

    <rect x="580" y="198" width="182" height="74" rx="10" fill="{p['surface_hi']}" stroke="{p['border']}" stroke-width="1"/>
    <rect x="580" y="210" width="3.5" height="50" rx="1.75" fill="{p['ac2']}"/>
    <text x="596" y="232" class="stat-num">30+ Screens</text>
    <text x="596" y="254" class="stat-lbl">Responsive Cross-Platform UI</text>

    <rect x="778" y="198" width="186" height="74" rx="10" fill="{p['surface_hi']}" stroke="{p['border']}" stroke-width="1"/>
    <rect x="778" y="210" width="3.5" height="50" rx="1.75" fill="{p['ac3']}"/>
    <text x="794" y="232" class="stat-num">Grade A+</text>
    <text x="794" y="254" class="stat-lbl">GrowIQ Flutter Lead Project</text>
  </g>

  <!-- Tech Pill Row -->
  {"".join(pill_svg)}
</g>

<rect x="1" y="1" width="998" height="354" rx="16" fill="none" stroke="{p['border']}" stroke-width="1.2"/>
</svg>
"""


def build_experience_svg(dark: bool) -> str:
    p = get_palette(dark)
    roles = [
        ("DEPI", "Flutter Developer Intern", "Jul 2026 – Present", "Clean Arch · BLoC · Firebase", p["ac1"]),
        ("Simplife EG", "Flutter Developer Trainee", "Jul 2025 – Aug 2026", "5+ Apps · 30+ Screens · -30% Load", p["ac2"]),
        ("iCareer", "Software Engineer Intern", "Aug 2026", "Agile/Jira · RCA · PR Reviews", p["ac3"]),
        ("Pharoxon", "Software Developer", "Aug 2024 – May 2025", "IoT Firmware · Alexa/Google · +25% RF", p["ac4"]),
    ]

    cards = []
    for i, (org, role, period, impact, accent) in enumerate(roles):
        x = 20 + i * 244
        cards.append(
            f"""  <g>
    <rect x="{x}" y="46" width="228" height="106" rx="11" fill="{p['surface_hi']}" stroke="{p['border']}" stroke-width="1"/>
    <rect x="{x + 14}" y="46" width="48" height="3" rx="1.5" fill="{accent}"/>
    <text x="{x + 14}" y="70" class="org" fill="{accent}">{escape(org)}</text>
    <text x="{x + 214}" y="70" text-anchor="end" class="period">{escape(period)}</text>
    <text x="{x + 14}" y="97" class="role">{escape(role)}</text>
    <text x="{x + 14}" y="122" class="impact">{escape(impact)}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="170" viewBox="0 0 1000 170" role="img" aria-label="Flutter and Software Engineering Experience">
<defs>
  <linearGradient id="ebg" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{p['bg1']}"/>
    <stop offset="100%" stop-color="{p['bg2']}"/>
  </linearGradient>
  <style>
    .hdr {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; font-weight: 700; letter-spacing: 1.5px; fill: {p['muted']}; }}
    .hdr-sub {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 11.5px; font-weight: 600; fill: {p['ac1']}; }}
    .org {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 13px; font-weight: 800; }}
    .period {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 10.5px; font-weight: 500; fill: {p['muted']}; }}
    .role {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 14px; font-weight: 700; fill: {p['title']}; }}
    .impact {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 11.5px; font-weight: 500; fill: {p['text']}; }}
  </style>
</defs>

<rect x="0.75" y="0.75" width="998.5" height="168.5" rx="14" fill="url(#ebg)" stroke="{p['border']}" stroke-width="1.2"/>
<text x="22" y="29" class="hdr">EXPERIENCE TIMELINE</text>
<text x="978" y="29" text-anchor="end" class="hdr-sub">ebramwagdy.online</text>

{chr(10).join(cards)}
</svg>
"""


def build_project_card(dark: bool, variant: str) -> str:
    p = get_palette(dark)
    if variant == "growiq":
        tag = "01 · FLUTTER + AI + IOT"
        badge = "GRADE A+"
        badge_c = p["ac3"]
        title = "GrowIQ"
        line1 = "Flutter Lead · Feature-First Clean Arch,"
        line2 = "6 IoT sensors, ML irrigation & AI chat."
        chips = ["Flutter", "BLoC", "go_router", "Firebase"]
        visual = f"""
  <line x1="20" y1="68" x2="304" y2="68" stroke="{p['border']}" stroke-width="1"/>
  <line x1="20" y1="88" x2="304" y2="88" stroke="{p['border']}" stroke-width="1" stroke-dasharray="3 3"/>
  <path d="M 22 94 Q 56 54, 92 78 T 162 66 T 232 82 T 298 58"
        fill="none" stroke="{p['ac3']}" stroke-width="2.4" stroke-linecap="round"/>
  <circle cx="92" cy="78" r="4" fill="{p['ac1']}"/>
  <circle cx="162" cy="66" r="4" fill="{p['ac3']}"/>
  <circle cx="298" cy="58" r="4.5" fill="{p['ac1']}">
    <animate attributeName="r" values="3.5;6;3.5" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text x="22" y="56" class="vis-label" fill="{p['ac3']}">LIVE GREENHOUSE TELEMETRY</text>"""
    elif variant == "lynko":
        tag = "02 · PRODUCTION APP"
        badge = "GOOGLE PLAY"
        badge_c = p["ac1"]
        title = "Lynko Pro"
        line1 = "Flutter Dev · Smart NFC digital identity,"
        line2 = "vCard sharing, Google Wallet & lead CRM."
        chips = ["Flutter", "Dart", "NFC", "Wallet"]
        visual = f"""
  <rect x="24" y="52" width="84" height="50" rx="7" fill="{p['surface_hi']}" stroke="{p['ac1']}" stroke-width="1.6"/>
  <rect x="33" y="62" width="16" height="11" rx="2" fill="{p['ac2']}" opacity="0.9"/>
  <line x1="33" y1="84" x2="88" y2="84" stroke="{p['muted']}" stroke-width="2" stroke-linecap="round"/>
  <line x1="33" y1="92" x2="66" y2="92" stroke="{p['muted']}" stroke-width="2" stroke-linecap="round"/>
  <path d="M 122 68 A 15 15 0 0 1 122 86" fill="none" stroke="{p['ac1']}" stroke-width="2" stroke-linecap="round">
    <animate attributeName="opacity" values="0.3;1;0.3" dur="1.8s" repeatCount="indefinite"/>
  </path>
  <path d="M 131 61 A 23 23 0 0 1 131 93" fill="none" stroke="{p['ac2']}" stroke-width="2" stroke-linecap="round">
    <animate attributeName="opacity" values="0.2;1;0.2" dur="1.8s" begin="0.35s" repeatCount="indefinite"/>
  </path>
  <text x="158" y="73" class="vis-label" fill="{p['ac1']}">NFC TAP &amp; VCARD</text>
  <text x="158" y="90" class="vis-sub">GOOGLE WALLET + CRM</text>"""
    else:
        tag = "03 · DEV COMMUNITY"
        badge = "FULL-STACK"
        badge_c = p["ac2"]
        title = "Flutter Hub"
        line1 = "Full-Stack Social App · Developer feeds,"
        line2 = "discussions, profiles & real-time sync."
        chips = ["Next.js", "React", "TypeScript", "Firebase"]
        visual = f"""
  <rect x="22" y="50" width="128" height="54" rx="8" fill="{p['surface_hi']}" stroke="{p['ac2']}" stroke-width="1.4"/>
  <circle cx="38" cy="66" r="6" fill="{p['ac1']}"/>
  <line x1="50" y1="63" x2="132" y2="63" stroke="{p['text']}" stroke-width="2" stroke-linecap="round"/>
  <line x1="50" y1="71" x2="108" y2="71" stroke="{p['muted']}" stroke-width="2" stroke-linecap="round"/>
  <rect x="32" y="83" width="40" height="10" rx="3" fill="{p['ac2']}" opacity="0.35"/>
  <rect x="78" y="83" width="46" height="10" rx="3" fill="{p['ac1']}" opacity="0.35"/>
  <text x="166" y="73" class="vis-label" fill="{p['ac2']}">DEV SOCIAL HUB</text>
  <text x="166" y="90" class="vis-sub">REAL-TIME FEEDS</text>"""

    chip_svg = []
    cx = 18
    for ch in chips:
        w = max(50, len(ch) * 7.2 + 16)
        chip_svg.append(
            f'<rect x="{cx}" y="198" width="{w:.1f}" height="24" rx="6" fill="{p["pill_bg"]}" stroke="{p["border"]}" stroke-width="1"/>'
            f'<text x="{cx + w/2:.1f}" y="214" text-anchor="middle" class="chip">{escape(ch)}</text>'
        )
        cx += w + 6

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="324" height="238" viewBox="0 0 324 238" role="img" aria-label="{escape(title)}">
<defs>
  <linearGradient id="cbg" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{p['bg1']}"/>
    <stop offset="100%" stop-color="{p['bg2']}"/>
  </linearGradient>
  <style>
    .tag {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 9.5px; font-weight: 700; letter-spacing: 0.8px; fill: {p['muted']}; }}
    .badge {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 9.5px; font-weight: 700; fill: {badge_c}; }}
    .vis-label {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 9.5px; font-weight: 700; }}
    .vis-sub {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 9px; fill: {p['muted']}; }}
    .title {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 19px; font-weight: 800; fill: {p['title']}; }}
    .desc {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 12.5px; fill: {p['text']}; }}
    .chip {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 10.5px; font-weight: 600; fill: {p['text']}; }}
  </style>
</defs>

<rect x="0.75" y="0.75" width="322.5" height="236.5" rx="14" fill="url(#cbg)" stroke="{p['border']}" stroke-width="1.2"/>
<text x="18" y="26" class="tag">{escape(tag)}</text>
<rect x="212" y="12" width="96" height="20" rx="10" fill="{p['surface_hi']}" stroke="{badge_c}" stroke-opacity="0.45" stroke-width="1"/>
<text x="260" y="25.5" text-anchor="middle" class="badge">{escape(badge)}</text>

<rect x="14" y="40" width="296" height="76" rx="10" fill="{p['surface']}" stroke="{p['border']}" stroke-width="1"/>
{visual}

<text x="18" y="144" class="title">{escape(title)}</text>
<text x="18" y="165" class="desc">{escape(line1)}</text>
<text x="18" y="182" class="desc">{escape(line2)}</text>

{"".join(chip_svg)}
</svg>
"""


def build_action_button(dark: bool, label: str, icon_type: str, accent_key: str) -> str:
    p = get_palette(dark)
    accent = p[accent_key]
    icons = {
        "globe": f'<circle cx="28" cy="22" r="7.5" fill="none" stroke="{accent}" stroke-width="1.7"/><ellipse cx="28" cy="22" rx="3.4" ry="7.5" fill="none" stroke="{accent}" stroke-width="1.3"/><line x1="20.5" y1="22" x2="35.5" y2="22" stroke="{accent}" stroke-width="1.3"/>',
        "linkedin": f'<rect x="20.5" y="14.5" width="15" height="15" rx="3" fill="none" stroke="{accent}" stroke-width="1.7"/><circle cx="24.5" cy="19" r="1" fill="{accent}"/><line x1="24.5" y1="21.5" x2="24.5" y2="26" stroke="{accent}" stroke-width="1.6" stroke-linecap="round"/><path d="M 28 26 L 28 22.2 A 2 2 0 0 1 32 22.2 L 32 26" fill="none" stroke="{accent}" stroke-width="1.6" stroke-linecap="round"/>',
        "mail": f'<rect x="19.5" y="15.5" width="17" height="13" rx="2.5" fill="none" stroke="{accent}" stroke-width="1.7"/><path d="M 20 16.5 L 28 22.8 L 36 16.5" fill="none" stroke="{accent}" stroke-width="1.6" stroke-linecap="round"/>',
        "code": f'<path d="M 24.5 17.5 L 19.5 22 L 24.5 26.5 M 31.5 17.5 L 36.5 22 L 31.5 26.5" fill="none" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    }
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="238" height="44" viewBox="0 0 238 44" role="img" aria-label="{escape(label)}">
  <rect x="0.75" y="0.75" width="236.5" height="42.5" rx="10" fill="{p['surface_hi']}" stroke="{p['border']}" stroke-width="1.2"/>
  <rect x="0.75" y="10" width="3.5" height="24" rx="1.75" fill="{accent}"/>
  {icons[icon_type]}
  <text x="48" y="26.5" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="13.5" font-weight="700" fill="{p['title']}">{escape(label)}</text>
</svg>
"""


def main() -> None:
    DIST_DIR.mkdir(parents=True, exist_ok=True)

    # Hero v2 (cache-busted) + legacy dark/light.svg
    dark_hero = build_hero_svg(True)
    light_hero = build_hero_svg(False)
    (DIST_DIR / "hero-v2-dark.svg").write_text(dark_hero, encoding="utf-8")
    (DIST_DIR / "hero-v2-light.svg").write_text(light_hero, encoding="utf-8")
    Path("dark.svg").write_text(dark_hero, encoding="utf-8")
    Path("light.svg").write_text(light_hero, encoding="utf-8")

    # Experience v2
    (DIST_DIR / "exp-v2-dark.svg").write_text(build_experience_svg(True), encoding="utf-8")
    (DIST_DIR / "exp-v2-light.svg").write_text(build_experience_svg(False), encoding="utf-8")

    # Project cards v2
    for variant in ("growiq", "lynko", "flutterhub"):
        (DIST_DIR / f"card-{variant}-v2-dark.svg").write_text(build_project_card(True, variant), encoding="utf-8")
        (DIST_DIR / f"card-{variant}-v2-light.svg").write_text(build_project_card(False, variant), encoding="utf-8")

    # Action dock buttons v2
    buttons = [
        ("portfolio", "ebramwagdy.online", "globe", "ac1"),
        ("linkedin", "LinkedIn", "linkedin", "ac2"),
        ("email", "Email Me", "mail", "ac3"),
        ("repos", "Repositories", "code", "ac4"),
    ]
    for slug, label, icon_type, accent_key in buttons:
        (DIST_DIR / f"btn-{slug}-v2-dark.svg").write_text(build_action_button(True, label, icon_type, accent_key), encoding="utf-8")
        (DIST_DIR / f"btn-{slug}-v2-light.svg").write_text(build_action_button(False, label, icon_type, accent_key), encoding="utf-8")

    print("Generated all v2 high-contrast Flutter SVGs successfully.")


if __name__ == "__main__":
    main()
