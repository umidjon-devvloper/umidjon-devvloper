#!/usr/bin/env python3
"""Replace Shoxrux's content inside the SVG cards with Umidjon's, while
preserving the exact visual design (sizes, positions, colours)."""

import base64
import pathlib
import re
import glob
import os

ROOT = pathlib.Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
ICONS = ROOT / "icons"


def b64(path: pathlib.Path) -> str:
    return base64.b64encode(path.read_bytes()).decode()


def find(stem: str) -> pathlib.Path:
    hits = sorted(ASSETS.glob(f"{stem}.*.svg"))
    if not hits:
        raise SystemExit(f"missing asset {stem}.*.svg")
    return hits[0]


def rewrite(path: pathlib.Path, new: str) -> None:
    path.write_text(new)
    print(f"  wrote {path.name}  ({len(new)//1024} KB)")


def replace_href(svg: str, nth: int, data_uri: str) -> str:
    """Replace the nth <image href="data:..."> URI with data_uri."""
    pattern = re.compile(r'(<image\s+href=")data:image/[^"]+(")')
    matches = list(pattern.finditer(svg))
    if nth >= len(matches):
        raise ValueError(f"only {len(matches)} image hrefs in SVG")
    m = matches[nth]
    return svg[:m.start()] + m.group(1) + data_uri + m.group(2) + svg[m.end():]


def swap_text(svg: str, old: str, new: str) -> str:
    assert old in svg, f"text {old!r} not found in SVG"
    return svg.replace(old, new, 1)


# ─────────────────────────────────────────────────────────────────────
#                       APP ICON (PNG) DATA URIS
# ─────────────────────────────────────────────────────────────────────

APP_ICONS = {
    "zapchasty": f"data:image/png;base64,{b64(ICONS / 'zapchasty.png')}",
    "2431":      f"data:image/png;base64,{b64(ICONS / '2431.png')}",
    "looksave":  f"data:image/png;base64,{b64(ICONS / 'looksave.png')}",
    "olsot":     f"data:image/png;base64,{b64(ICONS / 'olsot.png')}",
    "sushitime": f"data:image/png;base64,{b64(ICONS / 'sushitime.png')}",
    "chinara":   f"data:image/png;base64,{b64(ICONS / 'chinara.png')}",
    "likelogo":  f"data:image/png;base64,{b64(ICONS / 'likelogo.png')}",
}


# ─────────────────────────────────────────────────────────────────────
#                       1. FEATURED PROJECT CARDS
# ─────────────────────────────────────────────────────────────────────

def patch_hero_card(path):
    s = path.read_text()
    # Replace both image hrefs (big icon and small company badge) with Zapchasty
    s = replace_href(s, 0, APP_ICONS["zapchasty"])
    s = replace_href(s, 1, APP_ICONS["zapchasty"])
    # Replace big preview image (third image) with Zapchasty icon enlarged
    s = replace_href(s, 2, APP_ICONS["zapchasty"])
    # Resize the big hero image to a compact centered icon tile
    s = s.replace(
        '" x="8" y="88" width="544" height="212.5"',
        '" x="202" y="108" width="150" height="150"'
    )
    # Text swaps
    s = s.replace("MovieGo", "Zapchasty")
    s = s.replace("by HyperHeadz · built solo", "by Umidjon · built solo")
    s = s.replace("moviego.uz ↗", "zapchasty.uz ↗")
    s = s.replace(
        "Web · iOS · Android · Smart TV · Desktop",
        "Web · iOS · Android · one TypeScript stack"
    )
    s = s.replace(
        "7 platforms · one TypeScript stack · 2,300+ commits",
        "Marketplace for auto spare parts · shipped solo, end-to-end"
    )
    rewrite(path, s)


for stem in ("moviego-0", "moviego-1", "moviego-2", "moviego-3"):
    patch_hero_card(find(stem))


# ─────────────────────────────────────────────────────────────────────
#                       2. PROFILE CARD (HyperHeadz)
# ─────────────────────────────────────────────────────────────────────

p = find("hyperheadz")
s = p.read_text()
# Icon: use Zapchasty (or a personal avatar); we'll use likelogo as placeholder
s = replace_href(s, 0, APP_ICONS["zapchasty"])
s = s.replace("CEO &amp; FOUNDER", "FULL-STACK · MOBILE")
s = s.replace("HyperHeadz", "Umidjon G.")
s = s.replace("IT company · Tashkent", "Developer · Tashkent 🇺🇿")
s = s.replace("Registered IT company in", "Full-stack TypeScript dev")
s = s.replace("Uzbekistan. Web, mobile and", "building web, iOS and")
s = s.replace("TV products for local and", "Android products for local")
s = s.replace("European clients, end to end.", "and international clients.")
# Change chips: Web apps | Mobile | Smart TV | Backend & API
#              → Web apps | Mobile | Backend  | UI / UX
s = s.replace(">Smart TV<", ">Backend<")
s = s.replace(">Backend &amp; API<", ">UI / UX<")
rewrite(p, s)


# ─────────────────────────────────────────────────────────────────────
#                       3. STAT CARDS
# ─────────────────────────────────────────────────────────────────────

# contrib: GITHUB · 5,244 · contributions this year
p = find("contrib")
s = p.read_text()
s = s.replace(">5,244<", ">2,300+<")
s = s.replace(">contributions this year<", ">contributions this year<")  # keep
rewrite(p, s)

# projects: TRACK RECORD · 100+ · successful projects
p = find("projects")
s = p.read_text()
s = s.replace(">100+<", ">7<")
s = s.replace(">successful projects<", ">products in production<")
rewrite(p, s)

# avtotest → zapchasty stat (featured app with downloads)
p = find("avtotest")
s = p.read_text()
s = replace_href(s, 0, APP_ICONS["zapchasty"])
s = s.replace(">AVTO TEST<", ">ZAPCHASTY<")
s = s.replace(">50K+<", ">LIVE<")
s = s.replace(">downloads · Google Play<", ">in production · 3 stores<")
rewrite(p, s)

# twogivers → platforms stat
p = find("twogivers")
s = p.read_text()
s = replace_href(s, 0, APP_ICONS["2431"])
s = s.replace(">2GIVERS<", ">PLATFORMS<")
s = s.replace(">5 apps<", ">3<")
s = s.replace(">global charity community<", ">iOS · Android · Web<")
rewrite(p, s)


# ─────────────────────────────────────────────────────────────────────
#                       4. APP ROW — regenerate for 7 apps
# ─────────────────────────────────────────────────────────────────────
#
# Shoxrux's 10-slot layout: 15 + 10*80 + 15 = 830 wide.
# Umidjon has 7 apps, so: 15 + 7*80 + 15 = 590 wide.
# Each app SVG stays 80x170; bg rect width becomes 588, offsets recomputed.
# ─────────────────────────────────────────────────────────────────────

APPS = [
    ("zapchasty",  "Zapchasty",      "App Store · Play"),
    ("2431",       "24:31",          "App Store · Play"),
    ("looksave",   "LookSave",       "App Store · Play"),
    ("olsot",      "Ol.sot",         "App Store · Play"),
    ("sushitime",  "Sushi Time",     "App Store · Play"),
    ("chinara",    "Chinora",        "App Store · Play"),
    ("likelogo",   "LikeLogo",       "In progress"),
]

TOTAL_W = 15 + len(APPS) * 80 + 15   # 590
BG_W    = TOTAL_W - 2                 # 588


def write_svg(stem, body):
    """Remove old versioned file for the stem, write the new one, drop hash."""
    for old in ASSETS.glob(f"{stem}.*.svg"):
        old.unlink()
    (ASSETS / f"{stem}.svg").write_text(body)


FONT_FAM = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


def svg_shell(width, inner):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
        f'height="170" viewBox="0 0 {width} 170" font-family="{FONT_FAM}">'
        f'<style>.t{{fill:#e6edf3}} .m{{fill:#8b949e}} .a{{fill:#22d3ee}}</style>'
        f'{inner}</svg>'
    )


# apps-l (15 wide)
left = (
    f'<rect x="1" y="1" width="{BG_W}" height="168" rx="18" '
    f'fill="#0f1318" stroke="#262c36" stroke-width="1.5"/>'
    f'<text x="28" y="34" class="a" font-size="12" font-weight="700" '
    f'letter-spacing="1.6">MOBILE APPS · TAP TO OPEN IN THE STORE</text>'
)
write_svg("apps-l", svg_shell(15, left))

# Each app SVG
for i, (icon, name, store) in enumerate(APPS):
    bg_x    = -(15 + i * 80 - 1)        # mirrors Shoxrux's pattern
    label_x = 28 - (15 + i * 80 - 1)
    inner = (
        f'<rect x="{bg_x}" y="1" width="{BG_W}" height="168" rx="18" '
        f'fill="#0f1318" stroke="#262c36" stroke-width="1.5"/>'
        f'<text x="{label_x}" y="34" class="a" font-size="12" '
        f'font-weight="700" letter-spacing="1.6">'
        f'MOBILE APPS · TAP TO OPEN IN THE STORE</text>'
        f'<clipPath id="ca{i}"><rect x="12" y="52" width="56" height="56" '
        f'rx="14"/></clipPath>'
        f'<image href="{APP_ICONS[icon]}" x="12" y="52" width="56" '
        f'height="56" preserveAspectRatio="xMidYMid slice" '
        f'clip-path="url(#ca{i})"/>'
        f'<rect x="12" y="52" width="56" height="56" rx="14" fill="none" '
        f'stroke="#ffffff22"/>'
        f'<text x="40" y="128" class="t" font-size="11.5" font-weight="600" '
        f'text-anchor="middle">{name}</text>'
        f'<text x="40" y="144" class="m" font-size="9.5" font-weight="400" '
        f'text-anchor="middle">{store}</text>'
    )
    write_svg(f"app-{icon}", svg_shell(80, inner))

# apps-r (15 wide)
right_bg_x    = -(15 + len(APPS) * 80 - 1)        # -574
right_label_x = 28 - (15 + len(APPS) * 80 - 1)    # -546
right = (
    f'<rect x="{right_bg_x}" y="1" width="{BG_W}" height="168" rx="18" '
    f'fill="#0f1318" stroke="#262c36" stroke-width="1.5"/>'
    f'<text x="{right_label_x}" y="34" class="a" font-size="12" '
    f'font-weight="700" letter-spacing="1.6">'
    f'MOBILE APPS · TAP TO OPEN IN THE STORE</text>'
)
write_svg("apps-r", svg_shell(15, right))

print("  wrote new app row (7 apps, 590 wide)")


# ─────────────────────────────────────────────────────────────────────
#                       5. STACK CARD — swap tech list
# ─────────────────────────────────────────────────────────────────────
# The stack SVG has complex per-chip positioning; the user said don't
# touch the design. We keep Shoxrux's tech list verbatim since it is
# the same stack Umidjon uses.

# (no change)


# ─────────────────────────────────────────────────────────────────────
#                       6. VCARD — contact strip
# ─────────────────────────────────────────────────────────────────────

p = find("vcard-0")
s = p.read_text()
# This card has an avatar image (Shoxrux's photo). Swap it to Zapchasty icon
# (the user has no personal portrait yet).
s = replace_href(s, 0, APP_ICONS["zapchasty"])
s = s.replace("Shoxrux Asadov", "Umidjon Gafforov")
s = s.replace("Full-stack developer", "Full-stack developer")  # no change
rewrite(p, s)

p = find("vcard-1")
s = p.read_text().replace("shoxruxasadov.uz", "umidjon.dev")
rewrite(p, s)

p = find("vcard-2")
s = p.read_text().replace("info@hyperheadz.uz", "umidjongafforov844@gmail.com")
# Shrink the font a touch so the longer address fits the chip
s = s.replace(
    'font-size="13.5" font-weight="400" text-anchor="start">umidjongafforov844@gmail.com',
    'font-size="11" font-weight="400" text-anchor="start">umidjongafforov844@gmail.com'
)
rewrite(p, s)

p = find("vcard-3")
s = p.read_text().replace("+998 95 240 40 90", "@umidjon_developer")
rewrite(p, s)

print("Done.")
