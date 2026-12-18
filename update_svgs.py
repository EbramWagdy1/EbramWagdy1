import base64
from html import escape
from pathlib import Path

# ───────────────────── CONFIG ─────────────────────
USERNAME = "EbramWagdy1"
FULL_NAME = "Ebram Wagdy Samy"
EYEBROW = "SOFTWARE ENGINEER  ·  MOBILE & EMBEDDED SYSTEMS"
TAGLINE = "Architecting resilient Flutter apps and real-time IoT ecosystems — from clean UI to firmware."
HANDLE = "@EbramWagdy1"
LOCATION = "Cairo, Egypt · UTC+2"
STATUS_BADGE = "BUILDING MOBILE & IOT"

HIGHLIGHTS = [
    ("5+ Production Apps", "Clean Arch · BLoC · GetIt"),
    ("Real-Time IoT & AI", "ESP32 · MQTT · Firebase"),
    ("End-to-End Delivery", "Mobile · Firmware · Cloud"),
]

SPECS = [
    ("Stack", "Dart · Flutter · C/C++ · Python · TypeScript"),
    ("Architecture", "Clean Architecture · BLoC / Cubit · GetIt · Hive · REST"),
    ("Embedded", "ESP-IDF · Arduino · MQTT · OTA · Google Home & Alexa"),
    ("Connect", "ebramwagdy.online · linkedin.com/in/ebramwagdy · wagdyebram78@gmail.com"),
]

AVATAR_PATH = Path("avatar.png")


def load_avatar_data_uri() -> str:
    raw = AVATAR_PATH.read_bytes()
    mime = "image/png" if raw.startswith(b"\x89PNG") else "image/jpeg"
    b64 = base64.b64encode(raw).decode("ascii")
    return f"data:{mime};base64,{b64}"


def build_svg(dark: bool, avatar_uri: str) -> str:
    if dark:
        p = {
            "bg1": "#0B1221",
            "bg2": "#050811",
            "card": "#0D1526",
            "card_alt": "#111B30",
            "pill": "#0F1B33",
            "border": "#1E293B",
            "border_hi": "#334155",
            "dot_grid": "#38BDF8",
            "dot_op": "0.06",
            "ac1": "#22D3EE",
            "ac2": "#818CF8",
            "ac3": "#38BDF8",
            "title": "#F8FAFC",
            "text": "#CBD5E1",
            "muted": "#94A3B8",
            "dim": "#64748B",
            "emerald": "#10B981",
            "emerald_bg": "#064E3B",
            "chrome_bg": "#080E1A",
            "key": "#38BDF8",
        }
    else:
        p = {
            "bg1": "#FFFFFF",
            "bg2": "#F1F5F9",
            "card": "#FFFFFF",
            "card_alt": "#F8FAFC",
            "pill": "#EEF2FF",
            "border": "#E2E8F0",
            "border_hi": "#CBD5E1",
            "dot_grid": "#4F46E5",
            "dot_op": "0.05",
            "ac1": "#4F46E5",
            "ac2": "#0284C7",
            "ac3": "#7C3AED",
            "title": "#0F172A",
            "text": "#334155",
            "muted": "#475569",
            "dim": "#64748B",
            "emerald": "#059669",
            "emerald_bg": "#D1FAE5",
            "chrome_bg": "#F8FAFC",
            "key": "#4F46E5",
        }

    # Build 3 highlight metric cards
    highlight_svg = []
    for idx, (head, sub) in enumerate(HIGHLIGHTS):
        x = 414 + idx * 246
        highlight_svg.append(
            f"""  <g>
    <rect x="{x}" y="192" width="232" height="54" rx="10" fill="{p['card_alt']}" stroke="{p['border']}" stroke-width="1"/>
    <rect x="{x}" y="203" width="3" height="32" rx="1.5" fill="url(#accentGrad)"/>
    <text x="{x + 14}" y="215" class="metric-head">{escape(head)}</text>
    <text x="{x + 14}" y="234" class="metric-sub">{escape(sub)}</text>
  </g>"""
        )

    # Build 4 spec rows
    spec_svg = []
    for idx, (k, v) in enumerate(SPECS):
        y = 294 + idx * 27
        spec_svg.append(
            f"""  <g>
    <text x="414" y="{y}" class="spec-key">{escape(k)}</text>
    <text x="536" y="{y}" class="spec-val">{escape(v)}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="430" viewBox="0 0 1200 430" role="img" aria-label="Ebram Wagdy Samy - Software Engineer Profile">
<defs>
  <radialGradient id="bgGrad" cx="22%" cy="15%" r="90%">
    <stop offset="0%" stop-color="{p['bg1']}"/>
    <stop offset="100%" stop-color="{p['bg2']}"/>
  </radialGradient>

  <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{p['ac1']}">
      <animate attributeName="stop-color" values="{p['ac1']};{p['ac2']};{p['ac1']}" dur="9s" repeatCount="indefinite"/>
    </stop>
    <stop offset="100%" stop-color="{p['ac2']}">
      <animate attributeName="stop-color" values="{p['ac2']};{p['ac3']};{p['ac2']}" dur="9s" repeatCount="indefinite"/>
    </stop>
  </linearGradient>

  <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{p['border_hi']}"/>
    <stop offset="50%" stop-color="{p['border']}"/>
    <stop offset="100%" stop-color="{p['border_hi']}"/>
  </linearGradient>

  <pattern id="dotGrid" width="24" height="24" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1" fill="{p['dot_grid']}" opacity="{p['dot_op']}"/>
  </pattern>

  <clipPath id="avatarClip">
    <circle cx="192" cy="172" r="78"/>
  </clipPath>

  <clipPath id="outerClip">
    <rect x="1" y="1" width="1198" height="428" rx="18"/>
  </clipPath>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, 'Liberation Mono', 'Courier New', monospace; }}
    .chrome-txt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11.5px; fill: {p['dim']}; }}
    .status-txt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10px; font-weight: 700; letter-spacing: 1px; fill: {p['emerald']}; }}
    .handle {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 15px; font-weight: 700; fill: {p['key']}; }}
    .loc {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif; font-size: 12.5px; fill: {p['muted']}; }}
    .chip-txt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11.5px; font-weight: 600; fill: {p['text']}; }}
    .eyebrow {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11.5px; font-weight: 700; letter-spacing: 1.6px; fill: {p['key']}; }}
    .name {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif; font-size: 34px; font-weight: 800; letter-spacing: -0.6px; fill: {p['title']}; }}
    .tagline {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif; font-size: 14.5px; fill: {p['muted']}; }}
    .metric-head {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif; font-size: 13.5px; font-weight: 700; fill: {p['title']}; }}
    .metric-sub {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; fill: {p['dim']}; }}
    .spec-key {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 12.5px; font-weight: 700; fill: {p['key']}; }}
    .spec-val {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif; font-size: 13.5px; fill: {p['text']}; }}
  </style>
</defs>

<g clip-path="url(#outerClip)">
  <!-- Canvas Background -->
  <rect x="0" y="0" width="1200" height="430" fill="url(#bgGrad)"/>
  <rect x="0" y="0" width="1200" height="430" fill="url(#dotGrid)"/>

  <!-- Subtle ambient accent glow -->
  <circle cx="192" cy="172" r="140" fill="{p['ac1']}" opacity="0.06"/>
  <circle cx="1060" cy="120" r="180" fill="{p['ac2']}" opacity="0.05"/>

  <!-- Top Chrome Bar -->
  <rect x="0" y="0" width="1200" height="46" fill="{p['chrome_bg']}" opacity="0.88"/>
  <line x1="0" y1="46" x2="1200" y2="46" stroke="{p['border']}" stroke-width="1"/>

  <circle cx="28" cy="23" r="5" fill="#EF4444" opacity="0.85"/>
  <circle cx="46" cy="23" r="5" fill="#F59E0B" opacity="0.85"/>
  <circle cx="64" cy="23" r="5" fill="#10B981" opacity="0.85"/>
  <text x="86" y="27" class="chrome-txt">ebramwagdy.online  /  github.com/{USERNAME}</text>

  <!-- Right Status Pill -->
  <rect x="974" y="11" width="198" height="24" rx="12" fill="{p['emerald_bg']}" fill-opacity="0.45" stroke="{p['emerald']}" stroke-opacity="0.35" stroke-width="1"/>
  <circle cx="991" cy="23" r="3.5" fill="{p['emerald']}">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.6s" repeatCount="indefinite"/>
  </circle>
  <text x="1003" y="26.5" class="status-txt">{escape(STATUS_BADGE)}</text>

  <!-- Left Identity Panel -->
  <rect x="28" y="66" width="328" height="336" rx="16" fill="{p['card']}" fill-opacity="0.72" stroke="{p['border']}" stroke-width="1"/>

  <!-- Avatar Ring & Portrait -->
  <circle cx="192" cy="172" r="88" fill="none" stroke="url(#accentGrad)" stroke-width="1" opacity="0.28"/>
  <circle cx="192" cy="172" r="82" fill="none" stroke="url(#accentGrad)" stroke-width="2.5"/>
  <image href="{avatar_uri}" x="114" y="94" width="156" height="156" preserveAspectRatio="xMidYMid slice" clip-path="url(#avatarClip)"/>

  <!-- Handle & Location -->
  <text x="192" y="286" text-anchor="middle" class="handle">{HANDLE}</text>
  <text x="192" y="309" text-anchor="middle" class="loc">{LOCATION}</text>

  <!-- Domain Chips -->
  <rect x="46" y="336" width="140" height="32" rx="8" fill="{p['pill']}" stroke="{p['border']}" stroke-width="1"/>
  <text x="116" y="356" text-anchor="middle" class="chip-txt">Flutter · Dart</text>
  <rect x="198" y="336" width="140" height="32" rx="8" fill="{p['pill']}" stroke="{p['border']}" stroke-width="1"/>
  <text x="268" y="356" text-anchor="middle" class="chip-txt">ESP32 · IoT</text>

  <!-- Right Executive Engineering Panel -->
  <rect x="380" y="66" width="792" height="336" rx="16" fill="{p['card']}" fill-opacity="0.72" stroke="{p['border']}" stroke-width="1"/>

  <!-- Header -->
  <g>
    <text x="414" y="102" class="eyebrow">{escape(EYEBROW)}</text>
    <text x="414" y="142" class="name">{escape(FULL_NAME)}</text>
    <text x="414" y="170" class="tagline">{escape(TAGLINE)}</text>
  </g>

  <!-- Highlight Metric Cards -->
{chr(10).join(highlight_svg)}

  <!-- Divider -->
  <line x1="414" y1="266" x2="1138" y2="266" stroke="{p['border']}" stroke-width="1"/>

  <!-- Spec Table -->
{chr(10).join(spec_svg)}
</g>

<!-- Outer Crisp Border -->
<rect x="1" y="1" width="1198" height="428" rx="18" fill="none" stroke="url(#borderGrad)" stroke-width="1.5"/>
</svg>
"""


def main() -> None:
    avatar_uri = load_avatar_data_uri()
    Path("dark.svg").write_text(build_svg(True, avatar_uri), encoding="utf-8")
    Path("light.svg").write_text(build_svg(False, avatar_uri), encoding="utf-8")
    print("Generated dark.svg and light.svg successfully.")


if __name__ == "__main__":
    main()
