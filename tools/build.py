#!/usr/bin/env python3
"""Regenerates the banner, the link buttons and the README of this profile.

    pip install "fonttools[woff]"
    python3 tools/build.py

Every piece of text in the SVGs is drawn as outlines rather than set in a
webfont, because GitHub serves README images through its camo proxy, where no
font would ever load. Change a number in METRICS, STACK or PROJECTS below and
re-run; nothing is edited by hand.

Fonts in tools/fonts are Space Grotesk and JetBrains Mono, both SIL OFL 1.1.
Icons in tools/icons come from Simple Icons (CC0).
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
ASSETS = ROOT / "assets"
sys.path.insert(0, str(TOOLS))

from typeset import Face, draw, measure, hsl  # noqa: E402

GROTESK, MONO_FONT = TOOLS / "fonts/space-grotesk.woff2", TOOLS / "fonts/jetbrains-mono.woff2"
display = Face(GROTESK, 700)
semi = Face(GROTESK, 600)
mono = Face(MONO_FONT, 500)
mono_b = Face(MONO_FONT, 700)


# ---------------------------------------------------------------- banner ----
HERO_W, HERO_H, PAD = 1200, 430, 60
EASE = "0.16 1 0.3 1"

THEMES = {
    "dark": dict(
        bg=hsl(220, 14, 6), panel=hsl(220, 12, 9), border=hsl(220, 10, 18),
        fg=hsl(20, 10, 90), muted=hsl(220, 10, 54), primary=hsl(14, 100, 58),
        warm=hsl(28, 100, 64), ok=hsl(152, 55, 48), dots=0.07, glow=0.16, cell=0.85,
    ),
    "light": dict(
        bg=hsl(24, 30, 98), panel="#ffffff", border=hsl(220, 14, 88),
        fg=hsl(220, 16, 12), muted=hsl(220, 9, 42), primary=hsl(14, 92, 48),
        warm=hsl(28, 92, 46), ok=hsl(152, 60, 33), dots=0.13, glow=0.09, cell=0.9,
    ),
}

# Four figures, lifted straight from the CV hero stats.
METRICS = [("100k+", "ACTIVE USERS"), ("20+", "CAMPAIGN UIS"),
           ("50+", "SHARED COMPONENTS"), ("2+", "YEARS IN PRODUCTION")]
HERO_STACK = "angular · next.js · nest.js · typescript · python · postgresql"


def build_hero(t):
    o = []
    add = o.append

    # ---- defs: brand gradient, dot texture, corner glow, the sweeping wave ----
    add(f'''<defs>
<linearGradient id="name" x1="0" y1="0" x2="1" y2="0.35">
  <stop offset="0" stop-color="{t['fg']}"/><stop offset="0.55" stop-color="{t['fg']}"/>
  <stop offset="1" stop-color="{t['primary']}"/>
</linearGradient>
<linearGradient id="rule" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{t['primary']}"/><stop offset="1" stop-color="{t['warm']}"/>
</linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="{t['primary']}" stop-opacity="{t['glow']}"/>
  <stop offset="1" stop-color="{t['primary']}" stop-opacity="0"/>
</radialGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
  <circle cx="1.6" cy="1.6" r="1.6" fill="{t['muted']}" fill-opacity="{t['dots']}"/>
</pattern>
<linearGradient id="wave" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="250" y2="90">
  <stop offset="0" stop-color="{t['primary']}" stop-opacity="0"/>
  <stop offset="0.45" stop-color="{t['primary']}" stop-opacity="{t['cell']}"/>
  <stop offset="0.6" stop-color="{t['warm']}" stop-opacity="{t['cell']}"/>
  <stop offset="1" stop-color="{t['warm']}" stop-opacity="0"/>
  <animateTransform attributeName="gradientTransform" type="translate"
    values="620 -40; 1180 60" dur="3.8s" repeatCount="indefinite"/>
</linearGradient>''')

    # The contribution grid, declared once and painted twice: base, then wave.
    cols, rows, pitch, cw = 13, 7, 20, 15
    gx, gy = HERO_W - PAD - (cols * pitch - (pitch - cw)), 94
    cells = "".join(
        f'<rect x="{gx + c * pitch}" y="{gy + r * pitch}" width="{cw}" height="{cw}" rx="3.5"/>'
        for r in range(rows) for c in range(cols)
    )
    add(f'<g id="cells">{cells}</g></defs>')

    # ---- surface ----
    add(f'<rect width="{HERO_W}" height="{HERO_H}" rx="24" fill="{t["panel"]}"/>')
    add(f'<rect width="{HERO_W}" height="{HERO_H}" rx="24" fill="url(#dots)"/>')
    add(f'<ellipse cx="{HERO_W - 150}" cy="80" rx="420" ry="300" fill="url(#glow)"/>')
    add(f'<rect x="0.75" y="0.75" width="{HERO_W - 1.5}" height="{HERO_H - 1.5}" rx="23.25" '
        f'fill="none" stroke="{t["border"]}" stroke-width="1.5"/>')

    # ---- grid, lit by the wave ----
    add(f'<use href="#cells" xlink:href="#cells" fill="{t["border"]}"/>')
    add(f'<use href="#cells" xlink:href="#cells" fill="url(#wave)"/>')

    # ---- availability line ----
    add(f'<circle cx="{PAD + 5}" cy="70" r="5" fill="{t["ok"]}">'
        f'<animate attributeName="r" values="5;7.5;5" dur="2.6s" repeatCount="indefinite"/>'
        f'<animate attributeName="fill-opacity" values="1;.35;1" dur="2.6s" repeatCount="indefinite"/></circle>')
    s, w = draw(mono_b, "OPEN TO OPPORTUNITIES", 12.5, PAD + 20, 74.5, t["ok"], tracking=0.14)
    add(s)
    s, w2 = draw(mono, "  ·  TBILISI, GEORGIA  ·  UTC+4", 12.5, PAD + 20 + w, 74.5,
                 t["muted"], tracking=0.14)
    add(s)

    # ---- name, rising in once ----
    body, name_w = draw(display, "MERAB SAMKHARADZE", 72, PAD, 214, "#ffffff", tracking=-0.02)
    add(f'<defs><mask id="nm" maskUnits="userSpaceOnUse" x="0" y="0" width="{HERO_W}" height="{HERO_H}">'
        f'{body}</mask></defs>')
    add(f'<g opacity="0">'
        f'<rect x="{PAD}" y="148" width="{name_w:.1f}" height="82" fill="url(#name)" mask="url(#nm)"/>'
        f'<animate attributeName="opacity" values="0;1" dur="0.7s" begin="0.1s" fill="freeze"'
        f' calcMode="spline" keySplines="{EASE}"/>'
        f'<animateTransform attributeName="transform" type="translate" values="0 16; 0 0"'
        f' dur="0.9s" begin="0.1s" fill="freeze" calcMode="spline" keySplines="{EASE}"/></g>')

    # ---- accent rule, drawing itself ----
    add(f'<rect x="{PAD}" y="238" width="0" height="4" rx="2" fill="url(#rule)">'
        f'<animate attributeName="width" values="0;132" dur="0.8s" begin="0.5s" fill="freeze"'
        f' calcMode="spline" keySplines="{EASE}"/></rect>')

    # ---- role + stack ----
    s, rw = draw(semi, "Web Developer", 27, PAD, 296, t["fg"], tracking=-0.005)
    add(s)
    s, _ = draw(mono, "  /  front ends, APIs and the data behind them", 14,
                PAD + rw, 296, t["muted"])
    add(s)

    s, cw2 = draw(mono_b, "› ", 15, PAD, 336, t["primary"])
    s2, sw = draw(mono, HERO_STACK, 15, PAD + cw2, 336, t["fg"], opacity=0.72)
    add(s + s2)
    add(f'<rect x="{PAD + cw2 + sw + 4}" y="323" width="9" height="17" fill="{t["primary"]}">'
        f'<animate attributeName="opacity" values="1;1;0;0" dur="1.1s" repeatCount="indefinite"'
        f' calcMode="discrete"/></rect>')

    # ---- metric strip ----
    add(f'<rect x="{PAD}" y="366" width="{HERO_W - 2 * PAD}" height="1" fill="{t["border"]}"/>')
    widths = [measure(mono_b, v, 15) + 7 + measure(mono, l, 12.5, 0.1) for v, l in METRICS]
    gap = (HERO_W - 2 * PAD - sum(widths)) / (len(METRICS) - 1)
    x = PAD
    for i, (value, label) in enumerate(METRICS):
        if i:
            dw = measure(mono, "│", 12.5)
            s, _ = draw(mono, "│", 12.5, x - gap / 2 - dw / 2, 402, t["border"]); add(s)
        s, vw = draw(mono_b, value, 15, x, 402, t["primary"]); add(s)
        s, _ = draw(mono, label, 12.5, x + vw + 7, 401.5, t["muted"], tracking=0.1); add(s)
        x += widths[i] + gap

    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"'
            f' viewBox="0 0 {HERO_W} {HERO_H}" width="{HERO_W}" height="{HERO_H}" role="img"'
            f' aria-label="Merab Samkharadze — Web Developer, Tbilisi, Georgia">'
            f'<title>Merab Samkharadze — Web Developer</title>'
            + "".join(o) + "</svg>")


# --------------------------------------------------------------- buttons ----
BTN_H, PADX, ICON, GAP, R = 40, 17, 16, 10, 10
SURFACE, BORDER, TEXT = hsl(220, 12, 11), hsl(220, 10, 20), hsl(20, 10, 92)
ACCENT, ON_ACCENT = hsl(14, 100, 58), hsl(220, 14, 6)

# One pill per link. Deliberately theme-neutral: a dark pill reads as a button on
# GitHub's white and on its dark canvas alike, so there is only one file each.
BUTTONS = [
    ("portfolio", "PORTFOLIO", "vercel", None, True),
    ("linkedin", "LINKEDIN", "linkedin", "#0A66C2", False),
    ("email", "EMAIL", "gmail", "#EA4335", False),
    ("cv", "DOWNLOAD CV", "readdotcv", "#FF5D2A", False),
    ("github", "GITHUB", "github", "#E8E5E3", False),
]


def icon_path(name):
    t = (TOOLS / f"icons/{name}.svg").read_text()
    return re.search(r'<path[^>]*\sd="([^"]+)"', t).group(1)


def build_button(label, icon, icon_color, primary):
    tw = measure(mono_b, label, 12.5, 0.08)
    w = PADX * 2 + ICON + GAP + tw
    bg, fg = (ACCENT, ON_ACCENT) if primary else (SURFACE, TEXT)
    ic = ON_ACCENT if primary else (icon_color or ACCENT)
    s = ICON / 24

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {BTN_H}" '
         f'width="{w:.0f}" height="{BTN_H}" role="img" aria-label="{label.title()}">',
         f'<rect x="0.75" y="0.75" width="{w - 1.5:.0f}" height="{BTN_H - 1.5}" rx="{R}" fill="{bg}"'
         + ("" if primary else f' stroke="{BORDER}" stroke-width="1.5"') + "/>"]
    o.append(f'<g transform="translate({PADX} {(BTN_H - ICON) / 2}) scale({s:.5f})" fill="{ic}">'
             f'<path d="{icon_path(icon)}"/></g>')
    body, _ = draw(mono_b, label, 12.5, PADX + ICON + GAP, BTN_H / 2 + 4.6, fg, tracking=0.08)
    o.append(body + "</svg>")
    return "".join(o)


# ---------------------------------------------------------------- readme ----
USER = "MerabSamkharadze"
RAW = f"https://raw.githubusercontent.com/{USER}/{USER}/main/assets"
PORTFOLIO = "https://merab-samkharadze-portfolio.vercel.app"
LINKEDIN = "https://www.linkedin.com/in/merab-samkharadze-15301b131"
MAIL = "samkharadzemerab@gmail.com"

BADGE = "https://img.shields.io/badge/{label}-0D0F11?style=flat-square&logo={logo}&logoColor={color}"
PLAIN = "https://img.shields.io/badge/{label}-0D0F11?style=flat-square&labelColor=0D0F11&color=0D0F11"

STACK = [
    ("Front end", [
        ("Angular_14—21", "angular", "DD0031"), ("Next.js", "nextdotjs", "FFFFFF"),
        ("TypeScript", "typescript", "3178C6"), ("RxJS", "reactivex", "B7178C"),
        ("NgRx", "ngrx", "BA2BD2"), ("React", "react", "61DAFB"),
        ("JavaScript", "javascript", "F7DF1E"),
    ]),
    ("Back end", [
        ("Python", "python", "3776AB"), ("FastAPI", "fastapi", "009688"),
        ("NestJS", "nestjs", "E0234E"), ("Node.js", "nodedotjs", "5FA04E"),
        ("WebSockets", "socketdotio", "FFFFFF"), ("JWT_/_RBAC", "jsonwebtokens", "D63AFF"),
    ]),
    ("Data", [
        ("PostgreSQL", "postgresql", "4169E1"), ("Prisma", "prisma", "FFFFFF"),
        ("Supabase", "supabase", "3FCF8E"), ("MySQL", "mysql", "4479A1"),
        ("Neon", "neon", "00E599"),
    ]),
    ("Styling & markup", [
        ("SCSS_/_BEM", "sass", "CC6699"), ("Tailwind", "tailwindcss", "06B6D4"),
        ("CSS", "css", "663399"), ("HTML5", "html5", "E34F26"),
        ("PrimeNG", "primeng", "DD0031"),
    ]),
    ("Testing", [
        ("Vitest", "vitest", "6E9F18"), ("Jest", "jest", "C21325"),
        ("Jasmine_/_Karma", "jasmine", "8A4182"), ("Zod", "zod", "3E67B1"),
    ]),
    ("3D & canvas", [
        ("three.js", "threedotjs", "FFFFFF"), ("React_Three_Fiber", "react", "61DAFB"),
        ("WebGL", "webgl", "E34F26"),
    ]),
    ("Tooling", [
        ("Git", "git", "F05032"), ("Docker", "docker", "2496ED"), ("Nx", "nx", "4FA8FF"),
        ("Vite", "vite", "646CFF"), ("Vercel", "vercel", "FFFFFF"),
        ("Firebase", "firebase", "FFCA28"), ("Figma_/_Zeplin", "figma", "F24E1E"),
        ("Jira", "jira", "0052CC"), ("Postman", "postman", "FF6C37"),
    ]),
]


def badges(items):
    return " ".join(
        f'<img alt="{l.replace("_", " ")}" src="{BADGE.format(label=l, logo=g, color=c)}">'
        for l, g, c in items
    )


stack_rows = "\n".join(
    f'<tr><td width="170"><b>{group}</b></td><td>{badges(items)}</td></tr>'
    for group, items in STACK
)

# Re-add to PROJECTS the moment the repo is public:
# ("jobs-ge-crawler", "jobs-ge-crawler",
#      "A polite, restartable crawler that turns jobs.ge ads into rows you can query: "
#      "rate limiting that honours Retry-After, idempotent upserts so an interrupted run "
#      "just runs again, and raw pages kept so a parser fix replays offline. Georgian pay "
#      "lines and city names are the hard part, and the reason it has 44 tests.",
#      "Python · SQLite · requests · pytest", None),
PROJECTS = [
    ("ekho", "ekho",
     "Finds who and what is mentioned in Georgian-language audio — speech recognition with "
     "timestamps, Georgian morphology, and an LLM whose quote must appear in the transcript "
     "verbatim or the answer is thrown away. Early days: the toolchain, migrations and "
     "cross-platform CI are in, and the pipeline lands a stage at a time — each one "
     "keeping its state in Postgres so it can be retried.",
     "Python 3.12 · PostgreSQL · Docker · uv", None),
    ("Kvali", "chatwith",
     "Written conversations with reconstructions of people from history, built only from what "
     "they actually wrote — which first meant collecting it. A restartable scraper pulled 253 "
     "documents, 7.6 MB of Georgian, from Wikisource, the MediaWiki API and the National "
     "Library's digital archive, keeping the author's text and dropping the editors' notes. "
     "The model's quotations are then checked against that corpus word for word. The first "
     "voice is Ilia Chavchavadze.",
     "Node.js · TypeScript · MediaWiki API · Claude API", None),
    ("b2b-crm-api", "b2b-crm-api",
     "CRM API built the way I argue backends should be: encapsulated services, interface-driven "
     "providers, DTO validation on every request contract, JWT with role guards.",
     "NestJS · Prisma · PostgreSQL", None),
    ("AVP Simulator", "Parking-Model",
     "Interactive 3D model of an automated underground car park: a deterministic simulation "
     "engine, and a three.js scene that only ever visualises engine state.",
     "Next.js · three.js · R3F · zustand", "https://parkingmodel-lac.vercel.app"),
    ("ჩერია · cheria", "cheria",
     "Catalogue e-commerce for a Georgian handmade-crochet brand that until now sold only "
     "through Instagram DMs. Georgian-first, self-hosted Georgian fonts.",
     "Next.js · Neon Postgres · Tailwind", "https://cheria.ge"),
    ("flow", "flow",
     "Angular workspace built around NgRx — store, effects and entity adapters wired to "
     "Firebase, the pattern I use at work taken apart and rebuilt.",
     "Angular · NgRx · Firebase", "https://flow-wheat-omega.vercel.app"),
    ("portfolio", "portfolio",
     "Angular 21: standalone components, signal state, zoneless change detection, 47 unit "
     "tests, and ESLint rules that fail the build when an import crosses an architectural "
     "boundary.",
     "Angular · Tailwind · Vitest", PORTFOLIO),
]

project_rows = "\n".join(
    f'| [**{name}**](https://github.com/{USER}/{repo})'
    + (f'<br><sub>[live ↗]({live})</sub>' if live else '')
    + f' | {desc}<br><sub>{stack}</sub> |'
    for name, repo, desc, stack, live in PROJECTS
)

CARD = ("https://github-readme-stats.vercel.app/api/top-langs/?username={u}&layout=compact"
        "&hide_border=true&bg_color=0D0F11&title_color=FF5D2A&text_color=C9CDD4"
        "&langs_count=6&exclude_repo=chatwith,fullstack-hy2020.github.io&card_width=330")
STREAK = ("https://streak-stats.demolab.com?user={u}&hide_border=true&background=0D0F11"
          "&ring=FF5D2A&fire=FF9D47&currStreakLabel=FF5D2A&sideLabels=C9CDD4&dates=7E8695"
          "&stroke=292C32&sideNums=C9CDD4&currStreakNum=FF5D2A&excludeDaysLabel=7E8695"
          "&card_width=420")

README = f"""<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="{RAW}/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="{RAW}/hero-light.svg">
    <img alt="Merab Samkharadze — Web Developer, Tbilisi, Georgia" src="{RAW}/hero-dark.svg">
  </picture>
</p>

<p align="center">
  <a href="{PORTFOLIO}/"><img alt="Portfolio" src="{RAW}/btn-portfolio.svg"></a>
  <a href="{LINKEDIN}"><img alt="LinkedIn" src="{RAW}/btn-linkedin.svg"></a>
  <a href="mailto:{MAIL}"><img alt="Email" src="{RAW}/btn-email.svg"></a>
  <a href="{PORTFOLIO}/Merab_Samkharadze_CV.pdf"><img alt="Download CV" src="{RAW}/btn-cv.svg"></a>
</p>

## whoami

I build the whole page and what stands behind it: Angular and Next.js on the front, Nest.js and
Python on the back, and the PostgreSQL both of them talk to. All of it ships on the date marketing
picked — because that date does not move.

Right now that means **two production Angular products at the same time**: a promotions platform
with **100k+ active users**, and a cross-border HealthTech marketplace where I joined a codebase
somebody else had been writing for three and a half months and have since written **about 80%**
of it. On my own time I built and shipped a bilingual job board end to end — PostgreSQL schema,
row-level security, the crawlers that keep the feed full, and the SEO layer. All 303 commits are
mine.

I came to this from economics — BSc and MSc from Tbilisi State University — which is probably why
I measure before I optimise. It is how I found and deleted **7 seconds** of pointless work from a
page load, and how I proved a WebSocket failure was a server-side specification violation rather
than a client bug.

## Shipping right now

<table>
<tr>
<td width="33%" valign="top">

**Crocobet**<br>
<sub>Angular Developer · 07/2025 → now</sub>

Promotions and campaigns platform — leaderboards, prize wheels, quests, raffles. Real-time
campaign state in NgRx, a shared library every campaign is assembled from, and a launch calendar
that treats the date as a fact.

`100k+` active users<br>
`20+` campaign UIs shipped<br>
`50+` shared components<br>
`5` heaviest modules made lazy + OnPush

</td>
<td width="33%" valign="top">

**MedSocial**<br>
<sub>Angular Developer, remote · 06/2026 → now</sub>

Cross-border HealthTech marketplace. I joined an Angular 21 codebase three and a half months in,
audited it into a prioritised backlog, and built the whole doctor–patient chat over WebSockets:
presence, typing, optimistic send, an offline outbox and gap healing over REST.

`~80%` of the source is mine<br>
`9.4s → 0ms` listings page<br>
`33 → 0` failing spec files<br>
`86 → 540` tests

</td>
<td width="33%" valign="top">

**dasaqmdi.com**<br>
<sub>My own product · live</sub>

Bilingual job board serving seekers, employers and admins from one codebase. Idempotent crawlers
parse Georgian ad text from external sources into structured fields; search is built for how this
market actually types, Georgian words in Latin letters, expanded through transliteration before
the index.

`303` commits, all mine<br>
`53` row-level security policies<br>
`37` migrations across 14 tables<br>
`tsvector + GIN` full-text search

</td>
</tr>
</table>

<sub>Before that: React and Next.js at **Adaptcore** (09/2024 – 04/2025) — front end from an empty
repository to a live product three businesses run their day on. 25% faster loads, 15% fewer
post-release bugs after I made code review mandatory.</sub>

## Stack

<table width="100%">
{stack_rows}
</table>

## Working with AI

I build with Claude Code and Cursor in the loop — **ekho**, **dasaqmdi** and the parking simulator
each carry the instruction file that drives it — and nothing reaches a main branch because a model
said it was right.

The rule I work by is the one ekho enforces in code: a language model only ever verifies cheap,
high-recall candidates, and its answer is thrown away unless the quote it cites appears in the
transcript verbatim. Output that cannot be checked is not a result. In practice that means reading
generated code before running it, keeping `mypy --strict`, a linter and tests between a model and
the branch, and reviewing an AI-written migration or crawler exactly the way I review anyone else's.

## Built because I wanted it to exist

| Project | What it is |
|---|---|
{project_rows}

## On GitHub

<sub>Most of my production work lives in private and company repositories, so what follows counts
only the public side — side projects, experiments and the things I build in the evenings.</sub>

<p align="center">
  <img alt="Contribution streak" height="165" src="{STREAK.format(u=USER)}">
  <img alt="Most used languages" height="165" src="{CARD.format(u=USER)}">
</p>

## Say hello

I am open to new opportunities — front ends that have to hold up under real traffic, and the APIs,
crawlers and databases behind them. Angular, Next.js, Nest.js, Python. The fastest way to reach me
is email; the fullest picture is the portfolio.

<p align="center">
  <a href="{PORTFOLIO}/"><img alt="Portfolio" src="{RAW}/btn-portfolio.svg"></a>
  <a href="{LINKEDIN}"><img alt="LinkedIn" src="{RAW}/btn-linkedin.svg"></a>
  <a href="mailto:{MAIL}"><img alt="Email" src="{RAW}/btn-email.svg"></a>
</p>

<p align="center"><sub>თბილისიდან, ქართულად და ინგლისურად · Tbilisi, Georgia</sub></p>
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for theme, tokens in THEMES.items():
        p = ASSETS / f"hero-{theme}.svg"
        p.write_text(build_hero(tokens), encoding="utf-8")
        print(f"  {p.relative_to(ROOT)}")
    for slug, label, icon, color, primary in BUTTONS:
        p = ASSETS / f"btn-{slug}.svg"
        p.write_text(build_button(label, icon, color, primary), encoding="utf-8")
        print(f"  {p.relative_to(ROOT)}")
    p = ROOT / "README.md"
    p.write_text(README, encoding="utf-8")
    print(f"  {p.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
