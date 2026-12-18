# tools

The banner, the link buttons and `README.md` at the root of this repository are
generated, not hand-written. Everything a reader sees is driven by the data at
the top of `build.py` — metrics, stack, projects, colours.

```bash
pip install "fonttools[woff]"
python3 tools/build.py
```

| File | What it does |
|---|---|
| `build.py` | Draws `assets/hero-{dark,light}.svg`, the `assets/btn-*.svg` buttons, and writes `README.md` |
| `typeset.py` | Turns a string plus a variable font into SVG outline paths |
| `fonts/` | Space Grotesk and JetBrains Mono, both SIL OFL 1.1 |
| `icons/` | Brand marks from Simple Icons (CC0), except LinkedIn's, which that set no longer ships |

## Why the text is drawn as outlines

GitHub serves README images through its camo proxy, so an SVG rendered inside
an `<img>` can never load a webfont — a `font-family` would fall back to
whatever the reader happens to have installed, and the layout would shift with
it. Converting every glyph to a path costs about 65 KB per banner and buys
identical rendering everywhere.

## Design tokens

Lifted from the portfolio, so the two sites agree:

| Token | Value |
|---|---|
| Accent | `#ff5d2a` — `hsl(14 100% 58%)` |
| Canvas | `hsl(220 14% 6%)` |
| Display | Space Grotesk 700 |
| Mono | JetBrains Mono 500 / 700 |
