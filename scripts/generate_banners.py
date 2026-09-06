#!/usr/bin/env python3
"""Regenerate self-contained wiki banners with the integration's SVG branding.

Run from any directory: python3 scripts/generate_banners.py
Brand source: ha-energy-planner/custom_components/ha_energy_planner/icon.svg
"""

from html import escape
from pathlib import Path
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
NS = "{http://www.w3.org/2000/svg}"

# Topic icons share a 96 x 96 view box and rounded, unfilled strokes.
ICONS = {
    "installation": '<path d="M48 13v43m-15-15 15 15 15-15"/>'
    '<path d="M20 59v19h56V59"/><path d="M33 78v6h30v-6"/>',
    "setup": '<path d="M18 26h60M18 48h60M18 70h60"/>'
    '<circle cx="35" cy="26" r="7"/><circle cx="61" cy="48" r="7"/>'
    '<circle cx="40" cy="70" r="7"/>',
    "energy": '<path d="M15 62h66M20 62l8-27h40l8 27M24 49h48M41 35l-3 27'
    'm17-27 3 27M48 63v15M32 79h32"/>'
    '<path d="M63 20a9 9 0 0 0-18-1M54 5v3m18 4-3 3M36 12l3 3M76 24h-4"/>',
    "ev": '<path d="M15 60V40l7-15h39l9 15v20M15 40h55M15 60h55'
    'M22 60v10m41-10v10"/><path d="M26 50h5m24 0h5"/>'
    '<path d="M70 47h8a7 7 0 0 1 7 7v14a9 9 0 0 1-9 9H62"/>',
    "climate": '<path d="M15 44 48 16l33 28M24 39v40h48V39"/>'
    '<path d="M44 43a5 5 0 0 1 10 0v18a10 10 0 1 1-10 0Z"/>'
    '<path d="M49 49v20m16-20h4m-4 9h4"/>',
    "enphase": '<rect x="14" y="29" width="50" height="43" rx="7"/>'
    '<path d="M64 43h6v15h-6M40 38l-10 15h12l-5 11 15-19H40l4-7"/>'
    '<path d="m77 13 3 9 9 3-9 3-3 9-3-9-9-3 9-3Z"/>',
    "safety": '<path d="M48 13 77 24v22c0 19-14 32-29 39'
    'C33 78 19 65 19 46V24Z"/><path d="m33 48 11 11 21-23"/>',
    "troubleshooting": '<circle cx="42" cy="40" r="24"/>'
    '<path d="m60 59 20 21M23 43h10l6-14 8 23 6-12h7"/>',
    "development": '<path d="m30 28-20 20 20 20m36-40 20 20-20 20'
    'M55 19 41 77"/>',
    "upgrading": '<path d="M20 43a29 29 0 0 1 51-14l6 7M77 18v18H59'
    'M76 54a29 29 0 0 1-51 14l-6-7M19 79V61h18"/>'
    '<path d="M48 64V35m-9 9 9-9 9 9"/>',
}

# Slugs intentionally preserve existing wiki image URLs.
BANNERS = (
    ("home", "Energy Planner", "Plan locally. Review clearly. Control with confidence.", None),
    ("installation", "Installation", "Install, update, and connect to Home Assistant.", "installation"),
    ("hub-and-input-setup", "Setup and Configuration", "Your inputs, devices, and planning preferences.", "setup"),
    ("energy-planning", "Energy Planning", "Tariffs, solar, load forecasts, and battery reserves.", "energy"),
    ("ev-charging", "EV Charging", "The right charge, at the right time.", "ev"),
    ("climate-and-presence", "Climate and Presence", "Comfort-aware planning for your home.", "climate"),
    ("enphase-and-ai", "Enphase and AI", "Battery profiles and on-demand explanations.", "enphase"),
    ("safety-and-production", "Safety and Production", "Review, arm, pause, and recover safely.", "safety"),
    ("troubleshooting", "Troubleshooting", "Understand the evidence. Find the next step.", "troubleshooting"),
    ("development", "Development", "Architecture, validation, and contribution guides.", "development"),
    ("upgrading-and-changes", "Upgrading and Changes", "What's new, what's changed, and how to migrate.", "upgrading"),
)


def brand_parts() -> tuple[str, str]:
    """Embed the canonical icon without external image or font requests."""
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    icon = ET.parse(ROOT / "images/brand/energy-planner.svg").getroot()
    definitions = icon.find(f"{NS}defs")
    assert definitions is not None
    defs = "".join(ET.tostring(child, encoding="unicode") for child in definitions)
    shapes = "".join(
        ET.tostring(child, encoding="unicode")
        for child in icon
        if child.tag != f"{NS}defs"
    )
    return defs, shapes


def banner(title: str, subtitle: str, topic: str | None, defs: str, brand: str) -> str:
    """Build a readable banner with one shared visual hierarchy."""
    title_text, subtitle_text = escape(title), escape(subtitle)
    if topic is None:
        emblem = f'<g transform="translate(1008 35) scale(.82)">{brand}</g>'
        eyebrow = "HOME ASSISTANT INTEGRATION"
    else:
        emblem = f'''<rect x="1040" y="66" width="148" height="148" rx="38"
      fill="#123b3c" stroke="#397368" stroke-width="1.5"/>
    <g transform="translate(1060 86) scale(1.125)" fill="none" stroke="#c5f3d4"
      stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round">
      {ICONS[topic]}
    </g>'''
        eyebrow = "ENERGY PLANNER / GUIDE"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="280"
  viewBox="0 0 1280 280" role="img" aria-labelledby="banner-title banner-description">
  <title id="banner-title">{title_text}</title>
  <desc id="banner-description">{subtitle_text}</desc>
  <defs>
    <linearGradient id="background" x1="0" y1="0" x2="1280" y2="280" gradientUnits="userSpaceOnUse">
      <stop stop-color="#0b1d29"/><stop offset="1" stop-color="#10382c"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1280" y2="0" gradientUnits="userSpaceOnUse">
      <stop stop-color="#00a9ce"/><stop offset="1" stop-color="#43a047"/>
    </linearGradient>
    {defs}
    <clipPath id="frame"><rect width="1280" height="280" rx="20"/></clipPath>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="1280" height="280" fill="url(#background)"/>
    <circle cx="1114" cy="140" r="199" fill="none" stroke="#326655" stroke-opacity=".24"/>
    <circle cx="1114" cy="140" r="164" fill="none" stroke="#326655" stroke-opacity=".35"/>
    <path d="M885 280v-31a28 28 0 0 1 28-28h28M1280 46h-36a26 26 0 0 0-26 26v19"
      fill="none" stroke="#4a8e74" stroke-opacity=".4" stroke-width="2"/>
    <circle cx="941" cy="221" r="4" fill="#69b991"/>
    <circle cx="1218" cy="91" r="4" fill="#00a9ce"/>
    <rect y="275" width="1280" height="5" fill="url(#accent)"/>
    <g transform="translate(60 33) scale(.14)">{brand}</g>
    <g font-family="Arial, Helvetica, sans-serif">
      <text x="111" y="57" fill="#a5c6be" font-size="18" font-weight="700" letter-spacing="2">{eyebrow}</text>
      <text x="64" y="143" fill="#f5fbf8" font-size="52" font-weight="700" letter-spacing="-1">{title_text}</text>
      <text x="66" y="193" fill="#c1d5d0" font-size="27">{subtitle_text}</text>
    </g>
    <rect x="66" y="225" width="48" height="4" rx="2" fill="#00a9ce"/>
    <rect x="120" y="225" width="24" height="4" rx="2" fill="#43a047"/>
    {emblem}
  </g>
</svg>
'''


def main() -> None:
    defs, brand = brand_parts()
    for slug, title, subtitle, topic in BANNERS:
        output = ROOT / "images/banners" / f"{slug}.svg"
        svg = banner(title, subtitle, topic, defs, brand)
        output.write_text(
            "\n".join(line.rstrip() for line in svg.splitlines()) + "\n",
            encoding="utf-8",
        )
    print(f"Generated {len(BANNERS)} wiki banners.")


if __name__ == "__main__":
    main()
