import base64
from html import escape
from pathlib import Path

AVATAR_PATH = Path("avatar.png")
DIST_DIR = Path("dist")


def load_avatar_data_uri() -> str:
    raw = AVATAR_PATH.read_bytes()
    mime = "image/png" if raw.startswith(b"\x89PNG") else "image/jpeg"
    b64 = base64.b64encode(raw).decode("ascii")
    return f"data:{mime};base64,{b64}"


def get_palette(dark: bool) -> dict[str, str]:
    if dark:
        return {
            "bg1": "#060A14",
            "bg2": "#0B1120",
            "surface": "#0E1629",
            "surface_hi": "#131D35",
            "border": "#1E293B",
            "border_hi": "#334155",
            "grid": "#1E293B",
            "ac1": "#22D3EE",   # Cyan
            "ac2": "#818CF8",   # Indigo
            "ac3": "#10B981",   # Emerald
            "ac4": "#F59E0B",   # Amber
            "title": "#F8FAFC",
            "text": "#CBD5E1",
            "muted": "#94A3B8",
            "dim": "#64748B",
            "pill_bg": "#0F1B33",
            "badge_bg": "#064E3B",
        }
    return {
        "bg1": "#FFFFFF",
        "bg2": "#F1F5F9",
        "surface": "#FFFFFF",
        "surface_hi": "#F8FAFC",
        "border": "#CBD5E1",
        "border_hi": "#94A3B8",
        "grid": "#E2E8F0",
        "ac1": "#4F46E5",   # Indigo
        "ac2": "#0284C7",   # Cerulean
        "ac3": "#059669",   # Emerald
        "ac4": "#D97706",   # Amber
        "title": "#0F172A",
        "text": "#334155",
        "muted": "#475569",
        "dim": "#64748B",
        "pill_bg": "#EEF2FF",
        "badge_bg": "#D1FAE5",
    }


def corner_ticks(x: int, y: int, w: int, h: int, color: str, size: int = 10) -> str:
    x2, y2 = x + w, y + h
    return (
        f'<path d="M {x} {y + size} L {x} {y} L {x + size} {y} '
        f'M {x2 - size} {y} L {x2} {y} L {x2} {y + size} '
        f'M {x} {y2 - size} L {x} {y2} L {x + size} {y2} '
        f'M {x2 - size} {y2} L {x2} {y2} L {x2} {y2 - size}" '
        f'fill="none" stroke="{color}" stroke-width="1.6" stroke-linecap="square"/>'
    )


def build_hero_svg(dark: bool, avatar_uri: str) -> str:
    p = get_palette(dark)
    capabilities = [
        ("01", "MOBILE", "Cross-Platform Architecture", "Flutter · Dart · Clean Arch · BLoC · GetIt", p["ac1"], 456, 222),
        ("02", "SILICON", "Embedded & IoT Systems", "ESP32 · ESP-IDF · C/C++ · MQTT · OTA", p["ac4"], 822, 222),
        ("03", "CLOUD", "Backend & AI Integration", "Firebase · REST APIs · FCM · AI Agronomy", p["ac2"], 456, 308),
        ("04", "CRAFT", "Production Quality", "60fps Animations · Hive/SQLite · Google Play", p["ac3"], 822, 308),
    ]

    cap_svg = []
    for num, tag, head, sub, accent, cx, cy in capabilities:
        cap_svg.append(
            f"""  <g>
    <rect x="{cx}" y="{cy}" width="340" height="72" rx="10" fill="{p['surface_hi']}" stroke="{p['border']}" stroke-width="1"/>
    <rect x="{cx}" y="{cy + 14}" width="3" height="44" rx="1.5" fill="{accent}"/>
    <text x="{cx + 16}" y="{cy + 21}" class="cap-tag" fill="{accent}">[{num}] {escape(tag)}</text>
    <text x="{cx + 16}" y="{cy + 41}" class="cap-head">{escape(head)}</text>
    <text x="{cx + 16}" y="{cy + 59}" class="cap-sub">{escape(sub)}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="470" viewBox="0 0 1200 470" role="img" aria-label="Ebram Wagdy Samy - Silicon to Screen Engineering Profile">
<defs>
  <linearGradient id="canvasGrad" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{p['bg1']}"/>
    <stop offset="100%" stop-color="{p['bg2']}"/>
  </linearGradient>

  <linearGradient id="sigGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="{p['ac4']}"/>
    <stop offset="50%" stop-color="{p['ac1']}"/>
    <stop offset="100%" stop-color="{p['ac2']}"/>
  </linearGradient>

  <pattern id="archGrid" width="30" height="30" patternUnits="userSpaceOnUse">
    <path d="M 30 0 L 0 0 0 30" fill="none" stroke="{p['grid']}" stroke-width="0.6" opacity="0.45"/>
  </pattern>

  <clipPath id="outerClip">
    <rect x="1" y="1" width="1198" height="468" rx="18"/>
  </clipPath>

  <clipPath id="avatarClip">
    <circle cx="130" cy="158" r="56"/>
  </clipPath>

  <style>
    .mono-hdr {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10.5px; letter-spacing: 1.8px; fill: {p['dim']}; }}
    .status-txt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10px; font-weight: 700; letter-spacing: 1px; fill: {p['ac3']}; }}
    .id-tag {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10px; font-weight: 700; letter-spacing: 1.5px; fill: {p['ac1']}; }}
    .handle {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif; font-size: 18px; font-weight: 800; fill: {p['title']}; }}
    .sub-role {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11.5px; fill: {p['muted']}; }}
    .node-title {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; font-weight: 700; letter-spacing: 1px; fill: {p['title']}; }}
    .node-sub {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 9.5px; fill: {p['dim']}; }}
    .bus-caption {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 9.5px; letter-spacing: 2px; fill: {p['muted']}; }}
    .eyebrow {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; font-weight: 700; letter-spacing: 2px; fill: {p['ac1']}; }}
    .hero-name {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif; font-size: 40px; font-weight: 800; letter-spacing: -1px; fill: {p['title']}; }}
    .hero-lead {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif; font-size: 15px; fill: {p['muted']}; }}
    .cap-tag {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10px; font-weight: 700; letter-spacing: 1.2px; }}
    .cap-head {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif; font-size: 14px; font-weight: 700; fill: {p['title']}; }}
    .cap-sub {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; fill: {p['muted']}; }}
    .footer-txt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11.5px; fill: {p['muted']}; }}
  </style>
</defs>

<g clip-path="url(#outerClip)">
  <!-- Architectural Background -->
  <rect width="1200" height="470" fill="url(#canvasGrad)"/>
  <rect width="1200" height="470" fill="url(#archGrid)"/>

  <!-- Ambient Glows -->
  <circle cx="170" cy="180" r="180" fill="{p['ac1']}" opacity="0.06"/>
  <circle cx="1050" cy="110" r="200" fill="{p['ac2']}" opacity="0.06"/>

  <!-- Top Blueprint Header -->
  <line x1="0" y1="44" x2="1200" y2="44" stroke="{p['border']}" stroke-width="1"/>
  <text x="34" y="27" class="mono-hdr">EW // LABS  ·  SILICON TO SCREEN SPEC</text>
  <text x="720" y="27" class="mono-hdr">30.0444° N  31.2357° E  ·  CAIRO</text>

  <!-- Live Status Pill -->
  <rect x="976" y="10" width="190" height="24" rx="12" fill="{p['badge_bg']}" fill-opacity="0.45" stroke="{p['ac3']}" stroke-opacity="0.4" stroke-width="1"/>
  <circle cx="993" cy="22" r="3.5" fill="{p['ac3']}">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <text x="1005" y="25.5" class="status-txt">MOBILE &amp; IOT SYSTEMS</text>

  <!-- LEFT ARCHITECTURAL MODULE: Identity + Silicon-to-Screen Live Bus -->
  <rect x="34" y="66" width="392" height="370" rx="14" fill="{p['surface']}" fill-opacity="0.88" stroke="{p['border']}" stroke-width="1"/>
  {corner_ticks(34, 66, 392, 370, p['ac1'], 12)}

  <!-- Reticle Avatar -->
  <circle cx="130" cy="158" r="64" fill="none" stroke="{p['ac1']}" stroke-width="1" stroke-dasharray="6 5" opacity="0.7">
    <animateTransform attributeName="transform" type="rotate" from="0 130 158" to="360 130 158" dur="28s" repeatCount="indefinite"/>
  </circle>
  <circle cx="130" cy="158" r="59" fill="none" stroke="url(#sigGrad)" stroke-width="2"/>
  <image href="{avatar_uri}" x="74" y="102" width="112" height="112" preserveAspectRatio="xMidYMid slice" clip-path="url(#avatarClip)"/>

  <!-- Identity beside Reticle -->
  <text x="214" y="128" class="id-tag">ID // EBRAMWAGDY1</text>
  <text x="214" y="155" class="handle">@EbramWagdy1</text>
  <text x="214" y="179" class="sub-role">Flutter Lead Dev</text>
  <text x="214" y="198" class="sub-role">Embedded Firmware</text>

  <!-- Divider inside Left Module -->
  <line x1="54" y1="242" x2="406" y2="242" stroke="{p['border']}" stroke-width="1"/>

  <!-- SILICON NODE (ESP32) -->
  <g>
    <rect x="54" y="272" width="114" height="88" rx="10" fill="{p['surface_hi']}" stroke="{p['border_hi']}" stroke-width="1"/>
    <!-- Chip pins -->
    <line x1="48" y1="292" x2="54" y2="292" stroke="{p['ac4']}" stroke-width="2"/>
    <line x1="48" y1="306" x2="54" y2="306" stroke="{p['ac4']}" stroke-width="2"/>
    <line x1="48" y1="320" x2="54" y2="320" stroke="{p['ac4']}" stroke-width="2"/>
    <line x1="48" y1="334" x2="54" y2="334" stroke="{p['ac4']}" stroke-width="2"/>
    <!-- Mini IC icon -->
    <rect x="96" y="286" width="30" height="22" rx="4" fill="none" stroke="{p['ac4']}" stroke-width="1.5"/>
    <circle cx="152" cy="285" r="2.5" fill="{p['ac4']}">
      <animate attributeName="opacity" values="1;0.2;1" dur="1.4s" repeatCount="indefinite"/>
    </circle>
    <text x="111" y="328" text-anchor="middle" class="node-title">ESP32 MCU</text>
    <text x="111" y="345" text-anchor="middle" class="node-sub">C++ · MQTT</text>
  </g>

  <!-- SCREEN NODE (FLUTTER) -->
  <g>
    <rect x="292" y="272" width="114" height="88" rx="10" fill="{p['surface_hi']}" stroke="{p['border_hi']}" stroke-width="1"/>
    <!-- Mini Phone wireframe -->
    <rect x="338" y="282" width="22" height="30" rx="4" fill="none" stroke="{p['ac1']}" stroke-width="1.5"/>
    <line x1="344" y1="287" x2="354" y2="287" stroke="{p['ac1']}" stroke-width="1.5" stroke-linecap="round"/>
    <circle cx="390" cy="285" r="2.5" fill="{p['ac3']}">
      <animate attributeName="opacity" values="0.3;1;0.3" dur="1.8s" repeatCount="indefinite"/>
    </circle>
    <text x="349" y="328" text-anchor="middle" class="node-title">FLUTTER UI</text>
    <text x="349" y="345" text-anchor="middle" class="node-sub">BLoC · 60fps</text>
  </g>

  <!-- PCB SIGNAL TRACES & LIVE DATA PACKETS -->
  <path d="M 168 308 L 292 308" fill="none" stroke="{p['border_hi']}" stroke-width="1.5" stroke-dasharray="4 4"/>
  <path d="M 168 326 L 204 326 L 216 334 L 292 334" fill="none" stroke="url(#sigGrad)" stroke-width="1.8"/>

  <!-- Forward Telemetry Pulse (ESP32 -> Flutter) -->
  <circle r="3.5" fill="{p['ac1']}">
    <animateMotion dur="2.4s" repeatCount="indefinite" path="M 168 326 L 204 326 L 216 334 L 292 334"/>
  </circle>
  <!-- Return Command Pulse (Flutter -> ESP32) -->
  <circle r="2.8" fill="{p['ac4']}">
    <animateMotion dur="3.1s" repeatCount="indefinite" path="M 292 308 L 168 308"/>
  </circle>

  <text x="230" y="396" text-anchor="middle" class="bus-caption">HARDWARE  ⇄  CLOUD  ⇄  MOBILE</text>

  <!-- RIGHT ARCHITECTURAL MODULE -->
  <text x="456" y="92" class="eyebrow">00 // SYSTEMS &amp; MOBILE ARCHITECT</text>
  <text x="454" y="142" class="hero-name">Ebram Wagdy Samy</text>
  <text x="456" y="175" class="hero-lead">Engineering production Flutter applications and real-time IoT hardware ecosystems.</text>

  <line x1="456" y1="202" x2="1162" y2="202" stroke="{p['border']}" stroke-width="1"/>

  <!-- 2x2 Capability Matrix -->
{chr(10).join(cap_svg)}

  <!-- Bottom Contact Strip -->
  <line x1="456" y1="398" x2="1162" y2="398" stroke="{p['border']}" stroke-width="1"/>
  <text x="456" y="424" class="footer-txt">ebramwagdy.online   ·   linkedin.com/in/ebramwagdy   ·   wagdyebram78@gmail.com</text>
</g>

<!-- Outer Crisp Frame -->
<rect x="1" y="1" width="1198" height="468" rx="18" fill="none" stroke="{p['border_hi']}" stroke-width="1.2"/>
</svg>
"""


def build_project_card(dark: bool, variant: str) -> str:
    p = get_palette(dark)
    if variant == "growiq":
        tag = "01 // IOT + AI"
        badge = "GRADE A+"
        badge_c = p["ac3"]
        title = "GrowIQ"
        line1 = "Flutter Lead · Smart greenhouse platform"
        line2 = "with ESP32 telemetry & AI agronomy."
        chips = ["Flutter", "BLoC", "ESP32", "Firebase"]
        visual = f"""
  <!-- Sensor Grid & Live Telemetry Wave -->
  <line x1="22" y1="78" x2="358" y2="78" stroke="{p['border']}" stroke-width="1"/>
  <line x1="22" y1="100" x2="358" y2="100" stroke="{p['border']}" stroke-width="1" stroke-dasharray="3 3"/>
  <path d="M 24 106 Q 62 62, 100 88 T 176 74 T 252 94 T 328 66 L 356 76"
        fill="none" stroke="{p['ac3']}" stroke-width="2.2" stroke-linecap="round"/>
  <circle cx="100" cy="88" r="4" fill="{p['ac1']}"/>
  <circle cx="176" cy="74" r="4" fill="{p['ac3']}"/>
  <circle cx="328" cy="66" r="4.5" fill="{p['ac1']}">
    <animate attributeName="r" values="3.5;6;3.5" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text x="24" y="64" class="vis-label" fill="{p['ac3']}">6 LIVE SENSORS · AUTOMATED IRRIGATION</text>"""
    elif variant == "lynko":
        tag = "02 // PRODUCTION APP"
        badge = "GOOGLE PLAY"
        badge_c = p["ac1"]
        title = "Lynko Pro"
        line1 = "Mobile Dev · Digital business card & NFC"
        line2 = "networking with Google Wallet & CRM."
        chips = ["Flutter", "NFC", "Wallet", "REST"]
        visual = f"""
  <!-- NFC Card + Concentric Signal Arcs -->
  <rect x="26" y="60" width="94" height="58" rx="8" fill="{p['surface_hi']}" stroke="{p['ac1']}" stroke-width="1.5"/>
  <rect x="36" y="72" width="18" height="13" rx="2.5" fill="{p['ac4']}" opacity="0.85"/>
  <line x1="36" y1="98" x2="96" y2="98" stroke="{p['muted']}" stroke-width="2" stroke-linecap="round"/>
  <line x1="36" y1="106" x2="72" y2="106" stroke="{p['dim']}" stroke-width="2" stroke-linecap="round"/>
  <!-- NFC Waves -->
  <path d="M 136 78 A 18 18 0 0 1 136 100" fill="none" stroke="{p['ac1']}" stroke-width="2" stroke-linecap="round">
    <animate attributeName="opacity" values="0.25;1;0.25" dur="1.8s" repeatCount="indefinite"/>
  </path>
  <path d="M 146 70 A 28 28 0 0 1 146 108" fill="none" stroke="{p['ac1']}" stroke-width="2" stroke-linecap="round">
    <animate attributeName="opacity" values="0.2;1;0.2" dur="1.8s" begin="0.3s" repeatCount="indefinite"/>
  </path>
  <path d="M 156 62 A 38 38 0 0 1 156 116" fill="none" stroke="{p['ac2']}" stroke-width="2" stroke-linecap="round">
    <animate attributeName="opacity" values="0.15;0.9;0.15" dur="1.8s" begin="0.6s" repeatCount="indefinite"/>
  </path>
  <text x="190" y="85" class="vis-label" fill="{p['ac1']}">VCARD · TAP TO SHARE</text>
  <text x="190" y="103" class="vis-sub">GOOGLE WALLET &amp; LEAD CAPTURE</text>"""
    else:
        tag = "03 // EMBEDDED"
        badge = "+25% RELIABILITY"
        badge_c = p["ac4"]
        title = "Pharoxon 4CH Switch"
        line1 = "Software Dev · WiFi + RF smart relay"
        line2 = "firmware for Google Home & Alexa."
        chips = ["C / C++", "ESP-IDF", "MQTT", "OTA"]
        visual = f"""
  <!-- 4-Channel Relay Schematic -->
  <g>
    <rect x="24" y="64" width="52" height="50" rx="7" fill="{p['surface_hi']}" stroke="{p['ac4']}" stroke-width="1.3"/>
    <circle cx="50" cy="80" r="4" fill="{p['ac3']}"/>
    <text x="50" y="102" text-anchor="middle" class="vis-sub">CH 01</text>

    <rect x="86" y="64" width="52" height="50" rx="7" fill="{p['surface_hi']}" stroke="{p['border_hi']}" stroke-width="1.3"/>
    <circle cx="112" cy="80" r="4" fill="{p['ac3']}">
      <animate attributeName="opacity" values="1;0.25;1" dur="2.1s" repeatCount="indefinite"/>
    </circle>
    <text x="112" y="102" text-anchor="middle" class="vis-sub">CH 02</text>

    <rect x="148" y="64" width="52" height="50" rx="7" fill="{p['surface_hi']}" stroke="{p['border_hi']}" stroke-width="1.3"/>
    <circle cx="174" cy="80" r="4" fill="{p['dim']}"/>
    <text x="174" y="102" text-anchor="middle" class="vis-sub">CH 03</text>

    <rect x="210" y="64" width="52" height="50" rx="7" fill="{p['surface_hi']}" stroke="{p['ac4']}" stroke-width="1.3"/>
    <circle cx="236" cy="80" r="4" fill="{p['ac4']}"/>
    <text x="236" y="102" text-anchor="middle" class="vis-sub">CH 04</text>

    <text x="278" y="84" class="vis-label" fill="{p['ac4']}">WIFI + RF</text>
    <text x="278" y="102" class="vis-sub">ALEXA / GOOGLE</text>
  </g>"""

    chip_svg = []
    cx = 22
    for ch in chips:
        w = max(56, len(ch) * 8 + 20)
        chip_svg.append(
            f'<rect x="{cx}" y="220" width="{w}" height="24" rx="6" fill="{p["pill_bg"]}" stroke="{p["border"]}" stroke-width="1"/>'
            f'<text x="{cx + w/2:.1f}" y="236" text-anchor="middle" class="chip">{escape(ch)}</text>'
        )
        cx += w + 8

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="380" height="266" viewBox="0 0 380 266" role="img" aria-label="{escape(title)} Project Card">
<defs>
  <linearGradient id="cbg" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{p['bg1']}"/>
    <stop offset="100%" stop-color="{p['bg2']}"/>
  </linearGradient>
  <style>
    .tag {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10px; font-weight: 700; letter-spacing: 1.4px; fill: {p['muted']}; }}
    .badge {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 9.5px; font-weight: 700; letter-spacing: 0.8px; fill: {badge_c}; }}
    .vis-label {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 9.5px; font-weight: 700; letter-spacing: 1px; }}
    .vis-sub {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 9px; fill: {p['dim']}; }}
    .title {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif; font-size: 20px; font-weight: 800; fill: {p['title']}; }}
    .desc {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif; font-size: 13px; fill: {p['muted']}; }}
    .chip {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: {p['text']}; }}
  </style>
</defs>

<rect x="0.75" y="0.75" width="378.5" height="264.5" rx="14" fill="url(#cbg)" stroke="{p['border']}" stroke-width="1.2"/>
{corner_ticks(1, 1, 378, 264, badge_c, 9)}

<!-- Card Header -->
<text x="22" y="30" class="tag">{escape(tag)}</text>
<rect x="242" y="14" width="116" height="22" rx="11" fill="{p['surface_hi']}" stroke="{badge_c}" stroke-opacity="0.45" stroke-width="1"/>
<text x="300" y="28.5" text-anchor="middle" class="badge">{escape(badge)}</text>

<!-- Graphic Zone -->
<rect x="16" y="46" width="348" height="86" rx="10" fill="{p['surface']}" stroke="{p['border']}" stroke-width="1"/>
{visual}

<!-- Text Content -->
<text x="22" y="162" class="title">{escape(title)}</text>
<text x="22" y="185" class="desc">{escape(line1)}</text>
<text x="22" y="203" class="desc">{escape(line2)}</text>

<!-- Tech Chips -->
{"".join(chip_svg)}
</svg>
"""


def build_stack_svg(dark: bool) -> str:
    p = get_palette(dark)
    layers = [
        ("L1 // MOBILE & UI", p["ac1"], ["Flutter", "Dart", "Responsive UI/UX", "60fps Animations"]),
        ("L2 // ARCHITECTURE", p["ac2"], ["Clean Architecture", "BLoC / Cubit", "GetIt DI", "Hive · SQLite"]),
        ("L3 // SILICON & IOT", p["ac4"], ["C / C++", "ESP32 · ESP-IDF", "Arduino · MQTT", "WiFi/RF · OTA"]),
        ("L4 // CLOUD & OPS", p["ac3"], ["Firebase & FCM", "REST APIs", "Git & CI/CD", "Agile / Jira"]),
    ]

    cols = []
    for i, (label, accent, items) in enumerate(layers):
        x = 24 + i * 294
        bullets = "\n".join(
            f'    <circle cx="{x + 22}" cy="{98 + j * 27}" r="2.5" fill="{accent}"/>'
            f'<text x="{x + 34}" y="{102 + j * 27}" class="item">{escape(item)}</text>'
            for j, item in enumerate(items)
        )
        cols.append(
            f"""  <g>
    <rect x="{x}" y="52" width="276" height="148" rx="12" fill="{p['surface_hi']}" stroke="{p['border']}" stroke-width="1"/>
    <rect x="{x + 16}" y="52" width="64" height="3" rx="1.5" fill="{accent}"/>
    <text x="{x + 18}" y="76" class="layer-hdr" fill="{accent}">{escape(label)}</text>
{bullets}
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="222" viewBox="0 0 1200 222" role="img" aria-label="Core Engineering Stack Architecture">
<defs>
  <linearGradient id="sbg" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{p['bg1']}"/>
    <stop offset="100%" stop-color="{p['bg2']}"/>
  </linearGradient>
  <style>
    .hdr {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; font-weight: 700; letter-spacing: 1.8px; fill: {p['muted']}; }}
    .hdr-sub {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10px; fill: {p['dim']}; }}
    .layer-hdr {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10.5px; font-weight: 700; letter-spacing: 1.2px; }}
    .item {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif; font-size: 13.5px; font-weight: 600; fill: {p['text']}; }}
  </style>
</defs>

<rect x="0.75" y="0.75" width="1198.5" height="220.5" rx="16" fill="url(#sbg)" stroke="{p['border']}" stroke-width="1.2"/>
<text x="26" y="32" class="hdr">SYSTEM ARCHITECTURE // CORE STACK</text>
<text x="1174" y="32" text-anchor="end" class="hdr-sub">FULL-STACK HARDWARE TO MOBILE</text>

{chr(10).join(cols)}
</svg>
"""


def build_action_button(dark: bool, label: str, icon_type: str, accent_key: str) -> str:
    p = get_palette(dark)
    accent = p[accent_key]
    icons = {
        "globe": f'<circle cx="24" cy="21" r="7" fill="none" stroke="{accent}" stroke-width="1.6"/><ellipse cx="24" cy="21" rx="3.2" ry="7" fill="none" stroke="{accent}" stroke-width="1.3"/><line x1="17" y1="21" x2="31" y2="21" stroke="{accent}" stroke-width="1.3"/>',
        "linkedin": f'<rect x="17" y="14" width="14" height="14" rx="3" fill="none" stroke="{accent}" stroke-width="1.6"/><circle cx="21" cy="18.5" r="1" fill="{accent}"/><line x1="21" y1="21" x2="21" y2="25" stroke="{accent}" stroke-width="1.5" stroke-linecap="round"/><path d="M 24 25 L 24 21.5 A 1.8 1.8 0 0 1 27.5 21.5 L 27.5 25" fill="none" stroke="{accent}" stroke-width="1.5" stroke-linecap="round"/>',
        "mail": f'<rect x="16" y="15" width="16" height="12" rx="2.5" fill="none" stroke="{accent}" stroke-width="1.6"/><path d="M 16.5 16 L 24 22 L 31.5 16" fill="none" stroke="{accent}" stroke-width="1.5" stroke-linecap="round"/>',
        "code": f'<path d="M 21 17 L 16.5 21 L 21 25 M 27 17 L 31.5 21 L 27 25" fill="none" stroke="{accent}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
    }
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="196" height="42" viewBox="0 0 196 42" role="img" aria-label="{escape(label)}">
  <rect x="0.75" y="0.75" width="194.5" height="40.5" rx="10" fill="{p['surface_hi']}" stroke="{p['border']}" stroke-width="1.2"/>
  <rect x="0.75" y="10" width="3" height="22" rx="1.5" fill="{accent}"/>
  {icons[icon_type]}
  <text x="42" y="25.5" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="11.5" font-weight="700" fill="{p['title']}">{escape(label)}</text>
</svg>
"""


def main() -> None:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    avatar_uri = load_avatar_data_uri()

    # Hero cards
    Path("dark.svg").write_text(build_hero_svg(True, avatar_uri), encoding="utf-8")
    Path("light.svg").write_text(build_hero_svg(False, avatar_uri), encoding="utf-8")

    # Project cards
    for variant in ("growiq", "lynko", "pharoxon"):
        (DIST_DIR / f"card-{variant}-dark.svg").write_text(build_project_card(True, variant), encoding="utf-8")
        (DIST_DIR / f"card-{variant}-light.svg").write_text(build_project_card(False, variant), encoding="utf-8")

    # Stack blueprint
    (DIST_DIR / "stack-dark.svg").write_text(build_stack_svg(True), encoding="utf-8")
    (DIST_DIR / "stack-light.svg").write_text(build_stack_svg(False), encoding="utf-8")

    # Action dock buttons
    buttons = [
        ("portfolio", "ebramwagdy.online", "globe", "ac1"),
        ("linkedin", "in/ebramwagdy", "linkedin", "ac2"),
        ("email", "Email Me", "mail", "ac3"),
        ("repos", "Repositories", "code", "ac4"),
    ]
    for slug, label, icon_type, accent_key in buttons:
        (DIST_DIR / f"btn-{slug}-dark.svg").write_text(build_action_button(True, label, icon_type, accent_key), encoding="utf-8")
        (DIST_DIR / f"btn-{slug}-light.svg").write_text(build_action_button(False, label, icon_type, accent_key), encoding="utf-8")

    print("Generated all dual-theme SVGs successfully.")


if __name__ == "__main__":
    main()
