#!/usr/bin/env python3
"""Generate hand-crafted SVG cards for the profile README, in the style of
Shoxruxasadov's repo: GitHub-dark cards with cyan accent, rounded borders,
embedded app icons.  Each card is one SVG file in ../assets/."""

import base64
import os
import pathlib
import textwrap

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = ROOT / "scripts" / "icons"
ASSETS.mkdir(parents=True, exist_ok=True)

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
BG     = "#0f1318"
BORDER = "#262c36"
TEXT   = "#e6edf3"
MUTED  = "#8b949e"
ACCENT = "#22d3ee"
RED    = "#ff3b3b"
GREEN  = "#3fb950"


def head(w, h, extra_style=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" font-family="{FONT}">\n'
        f'<style>.t{{fill:{TEXT}}} .m{{fill:{MUTED}}} .a{{fill:{ACCENT}}} '
        f'.r{{fill:{RED}}} .g{{fill:{GREEN}}}{extra_style}</style>\n'
    )


def card(w, h, x=1, y=1, pad=1):
    return (
        f'<rect x="{x}" y="{y}" width="{w-2*pad}" height="{h-2*pad}" rx="18" '
        f'fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>\n'
    )


def b64_png(path):
    data = pathlib.Path(path).read_bytes()
    return base64.b64encode(data).decode()


def icon_image(path, x, y, size, rx, clip_id):
    b = b64_png(path)
    return (
        f'<clipPath id="{clip_id}"><rect x="{x}" y="{y}" width="{size}" '
        f'height="{size}" rx="{rx}"/></clipPath>'
        f'<image href="data:image/png;base64,{b}" x="{x}" y="{y}" '
        f'width="{size}" height="{size}" clip-path="url(#{clip_id})" '
        f'preserveAspectRatio="xMidYMid slice"/>'
    )


def write_svg(name, body):
    path = ASSETS / f"{name}.svg"
    path.write_text(body + "</svg>\n")
    print(f"  {name}.svg  ({path.stat().st_size // 1024} KB)")


# ─────────────────────────────────────────────────────────────────────────────
#                           HERO: project (left)
# ─────────────────────────────────────────────────────────────────────────────

def hero_project():
    w, h = 720, 370
    s = head(w, h)
    s += card(w, h)
    # icon + name + "by Umidjon · built solo"
    s += icon_image(ICONS / "zapchasty.png", 28, 26, 48, 12, "chz")
    s += (
        f'<text x="92" y="48" class="t" font-size="20" font-weight="700">Zapchasty</text>'
        f'<text x="92" y="68" class="m" font-size="12">by <tspan class="t" font-weight="700">Umidjon</tspan> · built solo</text>'
    )
    # URL top-right
    s += (
        f'<text x="{w-28}" y="48" class="a" font-size="12" font-weight="600" '
        f'text-anchor="end" letter-spacing="0.3">zapchasty.uz ↗</text>'
    )
    # Description block
    desc_y = 110
    s += (
        f'<text x="28" y="{desc_y}" class="t" font-size="13" font-weight="400">'
        f'<tspan x="28" dy="0">Marketplace for auto spare parts in Uzbekistan — catalog,</tspan>'
        f'<tspan x="28" dy="18">search, orders, chat and seller tools, shipping to iOS,</tspan>'
        f'<tspan x="28" dy="18">Android and the web from one TypeScript codebase.</tspan>'
        f'</text>'
    )
    # Platform line
    s += (
        f'<text x="28" y="210" class="t" font-size="13" font-weight="700">'
        f'<tspan>Web</tspan><tspan class="m" font-weight="400"> · </tspan>'
        f'<tspan>iOS</tspan><tspan class="m" font-weight="400"> · </tspan>'
        f'<tspan>Android</tspan></text>'
    )
    s += (
        f'<text x="28" y="232" class="m" font-size="12">'
        f'3 platforms · one TypeScript stack · shipped end-to-end</text>'
    )
    # Store buttons (bottom)
    btn_y = 280
    btn_h = 56
    # --- App Store (black, apple logo + text) ---
    s += (
        f'<g><rect x="28" y="{btn_y}" width="210" height="{btn_h}" rx="12" '
        f'fill="#ffffff"/>'
        # Apple logo (scaled, positioned at ~x=42, y=center)
        f'<g transform="translate(42,{btn_y+14}) scale(1.2)">'
        f'<path d="M17.05 20.28c-.98.95-2.05.88-3.08.54-1.09-.36-2.09-.37-3.24 0'
        f'-1.44.46-2.2.32-3.08-.54C2.79 15.22 3.51 7.5 9.05 7.22c1.35.07 2.29.74 '
        f'3.08.8 1.18-.18 2.31-.89 3.57-.79 1.51.12 2.65.72 3.4 1.81-3.12 1.87'
        f'-2.38 5.98.48 7.13-.57 1.5-1.31 2.99-2.54 4.11zM12 7c-.09-2.23 1.75-4.08 '
        f'3.83-4.26C16.11 5.2 13.86 7.03 12 7z" fill="#000"/>'
        f'</g>'
        f'<text x="80" y="{btn_y+22}" fill="#000" font-size="10">Download on the</text>'
        f'<text x="80" y="{btn_y+42}" fill="#000" font-size="18" font-weight="700" font-family="-apple-system,BlinkMacSystemFont,sans-serif">App Store</text>'
        f'</g>'
    )
    # --- Google Play (white, color triangle + text) ---
    s += (
        f'<g><rect x="258" y="{btn_y}" width="220" height="{btn_h}" rx="12" '
        f'fill="#ffffff"/>'
        # Play triangle (4 colored facets)
        f'<g transform="translate(272,{btn_y+14})">'
        f'<path d="M0 2 L0 26 L14 14 Z" fill="#00C853"/>'
        f'<path d="M0 2 L14 14 L20 10 Q22 8 20 6 L6 0 Z" fill="#FFC107"/>'
        f'<path d="M0 26 L14 14 L20 18 Q22 20 20 22 L6 28 Z" fill="#F44336"/>'
        f'<path d="M14 14 L20 10 L24 12 Q26 14 24 16 L20 18 Z" fill="#2196F3"/>'
        f'</g>'
        f'<text x="308" y="{btn_y+22}" fill="#000" font-size="10">GET IT ON</text>'
        f'<text x="308" y="{btn_y+42}" fill="#000" font-size="18" font-weight="700">Google Play</text>'
        f'</g>'
    )
    # --- Web (outlined, cyan) ---
    s += (
        f'<g><rect x="498" y="{btn_y}" width="200" height="{btn_h}" rx="12" '
        f'fill="none" stroke="{ACCENT}" stroke-width="1.5"/>'
        # Globe icon
        f'<g transform="translate(510,{btn_y+16})" fill="none" stroke="{ACCENT}" stroke-width="1.5">'
        f'<circle cx="12" cy="12" r="11"/>'
        f'<path d="M1 12 H23"/>'
        f'<path d="M12 1 Q4 12 12 23 Q20 12 12 1"/>'
        f'</g>'
        f'<text x="546" y="{btn_y+22}" fill="{MUTED}" font-size="10">VISIT WEB</text>'
        f'<text x="546" y="{btn_y+42}" class="a" font-size="18" font-weight="700">zapchasty.uz</text>'
        f'</g>'
    )
    return s


# ─────────────────────────────────────────────────────────────────────────────
#                           HERO: profile (right)
# ─────────────────────────────────────────────────────────────────────────────

def hero_profile():
    w, h = 360, 370
    s = head(w, h)
    s += card(w, h)
    # Top-right avatar circle (letter U)
    s += (
        f'<g><rect x="{w-70-24}" y="24" width="56" height="56" rx="14" '
        f'fill="#1a1f26" stroke="{BORDER}"/>'
        f'<text x="{w-70-24+28}" y="63" fill="{ACCENT}" font-size="26" '
        f'font-weight="800" text-anchor="middle">U</text></g>'
    )
    # Section label
    s += (
        f'<text x="28" y="48" class="a" font-size="11" font-weight="700" '
        f'letter-spacing="1.6">FULL-STACK · MOBILE</text>'
    )
    # Role row
    s += (
        f'<text x="28" y="72" class="m" font-size="12">Developer · Tashkent 🇺🇿</text>'
    )
    # Big name (single line)
    s += (
        f'<text x="28" y="128" class="t" font-size="26" '
        f'font-weight="800">Umidjon Gafforov</text>'
    )
    # Divider
    s += (
        f'<rect x="28" y="152" width="{w-56}" height="1" fill="{BORDER}"/>'
    )
    # Description
    s += (
        f'<text x="28" y="182" class="t" font-size="13">'
        f'<tspan x="28" dy="0">Full-stack TypeScript dev</tspan>'
        f'<tspan x="28" dy="20">building web, iOS and</tspan>'
        f'<tspan x="28" dy="20">Android products for local</tspan>'
        f'<tspan x="28" dy="20">and international clients,</tspan>'
        f'<tspan x="28" dy="20">end-to-end.</tspan>'
        f'</text>'
    )
    # Chip row
    chips = ["Web apps", "Mobile", "Backend", "UI/UX"]
    cx, cy = 28, 300
    for label in chips:
        tw = len(label) * 7 + 22
        s += (
            f'<rect x="{cx}" y="{cy}" width="{tw}" height="26" rx="13" '
            f'fill="none" stroke="{BORDER}"/>'
            f'<text x="{cx + tw/2}" y="{cy+17}" class="t" font-size="11" '
            f'text-anchor="middle">{label}</text>'
        )
        cx += tw + 8
        if cx + 60 > w - 28:
            cx = 28; cy += 32
    return s


# ─────────────────────────────────────────────────────────────────────────────
#                               STAT CARDS
# ─────────────────────────────────────────────────────────────────────────────

def stat_card(w, h, label, big, sub, glyph="github"):
    s = head(w, h)
    s += card(w, h)
    # Icon in 20x20 box at top-left (x=22, y=22)
    if glyph == "github":
        s += (
            '<path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 '
            '11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724'
            '-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744'
            '.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 '
            '2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332'
            '-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 '
            '0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 '
            '3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176'
            '.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 '
            '1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 '
            f'22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12" fill="{TEXT}" '
            'transform="translate(22 22) scale(0.8333)"/>'
        )
    elif glyph == "rocket":
        # Simple box with check-mark (20x20)
        s += (
            f'<rect x="22" y="23" width="20" height="18" rx="3" '
            f'fill="none" stroke="{TEXT}" stroke-width="1.6"/>'
            f'<path d="M27 33 L31 37 L38 28" fill="none" stroke="{ACCENT}" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    elif glyph == "device":
        # Phone + tablet (compact)
        s += (
            f'<rect x="22" y="22" width="12" height="20" rx="2.5" '
            f'fill="none" stroke="{TEXT}" stroke-width="1.6"/>'
            f'<circle cx="28" cy="39" r="0.8" fill="{TEXT}"/>'
            f'<rect x="36" y="25" width="10" height="14" rx="1.5" '
            f'fill="none" stroke="{ACCENT}" stroke-width="1.6"/>'
        )
    elif glyph == "spark":
        s += (
            f'<path d="M32 22 L34 32 L44 34 L34 36 L32 46 L30 36 L20 34 L30 32 Z" '
            f'fill="{ACCENT}"/>'
        )
    s += (
        f'<text x="52" y="37" class="a" font-size="12" font-weight="700" '
        f'letter-spacing="1.6">{label}</text>'
    )
    big_size = 40 if len(big) <= 6 else 30
    s += (
        f'<text x="22" y="110" class="t" font-size="{big_size}" '
        f'font-weight="800">{big}</text>'
    )
    s += (
        f'<text x="22" y="142" class="m" font-size="13">{sub}</text>'
    )
    return s


# ─────────────────────────────────────────────────────────────────────────────
#                               APPS ROW
# ─────────────────────────────────────────────────────────────────────────────

def apps_row(apps):
    """One wide card containing all app icons in a row."""
    w, h = 1120, 200
    s = head(w, h)
    s += card(w, h)
    s += (
        f'<text x="28" y="40" class="a" font-size="12" font-weight="700" '
        f'letter-spacing="1.6">MOBILE APPS · TAP TO OPEN THE STORE</text>'
    )
    count = len(apps)
    gap = 20
    icon = 72
    cell_w = (w - 56 - gap * (count - 1)) / count
    for i, app in enumerate(apps):
        cx = 28 + i * (cell_w + gap)
        ix = cx + (cell_w - icon) / 2
        iy = 68
        s += icon_image(ICONS / app["icon"], ix, iy, icon, 16, f"ca{i}")
        s += (
            f'<text x="{cx + cell_w/2}" y="{iy + icon + 24}" class="t" '
            f'font-size="12" font-weight="700" text-anchor="middle">{app["name"]}</text>'
        )
        s += (
            f'<text x="{cx + cell_w/2}" y="{iy + icon + 42}" class="m" '
            f'font-size="10" text-anchor="middle">{app["store"]}</text>'
        )
    return s


# ─────────────────────────────────────────────────────────────────────────────
#                               STACK CARD
# ─────────────────────────────────────────────────────────────────────────────

def stack_card(techs):
    w, h = 1120, 170
    s = head(w, h)
    s += card(w, h)
    s += (
        f'<text x="28" y="40" class="a" font-size="12" font-weight="700" '
        f'letter-spacing="1.6">STACK</text>'
    )
    # Chips
    cx, cy = 28, 68
    row_h = 36
    for tech in techs:
        tw = len(tech) * 7.2 + 32
        s += (
            f'<rect x="{cx}" y="{cy}" width="{tw}" height="28" rx="14" '
            f'fill="#161b22" stroke="{BORDER}"/>'
            f'<text x="{cx + tw/2}" y="{cy+19}" class="t" font-size="12" '
            f'font-weight="600" text-anchor="middle">{tech}</text>'
        )
        cx += tw + 10
        if cx + 120 > w - 28:
            cx = 28; cy += row_h
    return s


# ─────────────────────────────────────────────────────────────────────────────
#                               SOCIAL CARDS
# ─────────────────────────────────────────────────────────────────────────────

def social_card(w, h, label, color, glyph_path=None):
    s = head(w, h)
    s += card(w, h)
    s += (
        f'<text x="28" y="40" class="a" font-size="11" font-weight="700" '
        f'letter-spacing="1.6">SOCIAL</text>'
    )
    # Big label
    s += (
        f'<text x="28" y="80" class="t" font-size="20" font-weight="800">{label}</text>'
    )
    s += (
        f'<text x="28" y="100" class="m" font-size="11">tap to open ↗</text>'
    )
    # Color dot
    s += (
        f'<circle cx="{w-30}" cy="34" r="6" fill="{color}"/>'
    )
    return s


# ─────────────────────────────────────────────────────────────────────────────
#                               VCARD
# ─────────────────────────────────────────────────────────────────────────────

def vcard_name():
    w, h = 400, 130
    s = head(w, h)
    s += card(w, h)
    s += (
        f'<rect x="22" y="22" width="48" height="48" rx="12" '
        f'fill="#1a1f26" stroke="{BORDER}"/>'
        f'<text x="46" y="55" fill="{ACCENT}" font-size="22" '
        f'font-weight="800" text-anchor="middle">U</text>'
    )
    s += (
        f'<text x="86" y="50" class="t" font-size="18" font-weight="800">'
        f'Umidjon Gafforov</text>'
        f'<text x="86" y="70" class="m" font-size="12">Full-stack developer</text>'
    )
    return s


def vcard_link(label, icon):
    w, h = 300, 130
    s = head(w, h)
    s += card(w, h)
    # Icon circle
    s += (
        f'<circle cx="46" cy="65" r="20" fill="#161b22" stroke="{BORDER}"/>'
        f'<text x="46" y="71" class="a" font-size="18" font-weight="800" '
        f'text-anchor="middle">{icon}</text>'
    )
    s += (
        f'<text x="80" y="60" class="m" font-size="10" letter-spacing="1.4" '
        f'font-weight="700">CONTACT</text>'
        f'<text x="80" y="82" class="t" font-size="14" font-weight="700">{label}</text>'
    )
    return s


# ─────────────────────────────────────────────────────────────────────────────
#                                   MAIN
# ─────────────────────────────────────────────────────────────────────────────

def main():
    print("Generating SVGs...")

    write_svg("hero-project", hero_project())
    write_svg("hero-profile", hero_profile())

    write_svg("stat-contrib",   stat_card(265, 170, "GITHUB",      "2,300+",   "contributions this year", "github"))
    write_svg("stat-shipped",   stat_card(265, 170, "SHIPPED",     "7",        "products in production",  "rocket"))
    write_svg("stat-platforms", stat_card(265, 170, "PLATFORMS",   "3",        "iOS · Android · Web",     "device"))
    write_svg("stat-exp",       stat_card(265, 170, "EXPERIENCE",  "3+ YRS",   "building products",       "spark"))

    apps = [
        {"name": "Zapchasty",     "icon": "zapchasty.png",  "store": "App Store · Play · Web"},
        {"name": "24:31",         "icon": "2431.png",       "store": "App Store · Play · Web"},
        {"name": "LookSave",      "icon": "looksave.png",   "store": "App Store · Play · Web"},
        {"name": "Ol.sot",        "icon": "olsot.png",      "store": "App Store · Play"},
        {"name": "Sushi Time",    "icon": "sushitime.png",  "store": "App Store · Play · Web"},
        {"name": "Chinora School","icon": "chinara.png",    "store": "App Store · Play"},
        {"name": "LikeLogo",      "icon": "likelogo.png",   "store": "In progress"},
    ]
    write_svg("apps", apps_row(apps))

    stack = [
        "NestJS", "Node.js", "Next.js", "React Native", "Expo",
        "TypeScript", "Tailwind CSS", "PostgreSQL", "Prisma",
        "MongoDB", "Redis", "Socket.IO", "Firebase",
        "Docker", "Vercel", "Figma", "Git",
    ]
    write_svg("stack", stack_card(stack))

    write_svg("social-telegram",  social_card(265, 110, "Telegram",  "#26A5E4"))
    write_svg("social-instagram", social_card(265, 110, "Instagram", "#E4405F"))
    write_svg("social-linkedin",  social_card(265, 110, "LinkedIn",  "#0A66C2"))
    write_svg("social-github",    social_card(265, 110, "GitHub",    "#ffffff"))

    write_svg("vcard-name",  vcard_name())
    write_svg("vcard-web",   vcard_link("umidjon.dev",                "@"))
    write_svg("vcard-email", vcard_link("umidjongafforov844@gmail.com", "✉"))
    write_svg("vcard-phone", vcard_link("Telegram DM",                 "↗"))

    print("Done.")


if __name__ == "__main__":
    main()
