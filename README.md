# tablemate website

The static landing page for [tablemate.dev](https://tablemate.dev/). To preview it
locally, run from this directory:

```sh
python3 -m http.server 8000
```

Open <http://localhost:8000/>. The site has no build step; GitHub Pages can publish
the repository root (`.nojekyll` skips Jekyll), and `CNAME` keeps the custom domain.
`privacy.html` is the privacy notice for the website and the online playground; update
it if either starts to store or send anything.

The playground links point to `https://tablemate-dev.github.io/tm/`, where the static
playground (`make site` in the tablemate repository, `web/dist/`) is to be published.
The repository links work once `tablemate-dev/tm` is public.

## Content

The texts are drawn from the tablemate repository: `README.md`, `docs/language.md`
and `docs/benchmark.md` (the 35/75 against 3/75 comparison is run 4 there). The
example is `problems/rostering/museum-six.txt` and its reference model,
`models/rostering/museum_six.tm`:

- the whole model, under "The whole model", is that file with the days and parts
  spelled as the plan's headings (`Saturday`, `Mor`...), its alternative comment dropped and
  its first comment line split in two; it is highlighted with the classes
  `comment`, `string`, `number`, `keyword`, `table` and `column` (the playground's
  token colours); the hero shows an excerpt of it;
- the plan is what `swipl src/answer.pl models/rostering/museum_six.tm` prints
  (objective 2);
- "Open it in the playground" carries the model in its `#share=` fragment, made with
  `shareLink` from the repository's `web/static/share.mjs` (title
  `rostering/museum-six`, source `rostering`/`museum-six`). Regenerate the code and the
  link if the model changes.

## Colours

`style.css` defines both themes as variables: green-greys around `#233536` (the primary
button in the light theme), with every text colour at 4.5:1 contrast or more on the
backgrounds it sits on. The code's token colours are the playground's, so that the code
matches the screenshots. If the accent changes, regenerate the icons and `og-card.png`
with `tools/make_assets.py` (below).

## Assets

- `logo.png` (320 px wide) is `tm_logo.png` from the logo sources, trimmed, with its
  alpha stretched to full opacity; the pages use it as a CSS mask (`.logo`), so it takes
  the theme's colours. `favicon.png` (64 px) and `apple-touch-icon.png` (180 px, on
  white) are the same mark in the light theme's accent, `#2f6663`.
- `playground-light.webp` and `playground-dark.webp` are 1920×911 screenshots of the
  local playground, one per theme; the page shows the one that matches.
- `og-card.png` is the 1200×630 social preview: the mark and the headline in the site's
  fonts and light-theme colours.
- `tools/make_assets.py` makes these three from `logo.png` and the fonts, with ImageMagick
  7 only: `python3 tools/make_assets.py` for the current accent, or
  `python3 tools/make_assets.py '#3b6fd4'` for another (`--help` lists the card's other
  colours, and `--out` writes elsewhere). The card's layout is at the script's top.
- The fonts, Google Sans and Google Sans Code, are the playground's (`web/static/fonts`),
  with their licences in `assets/fonts/`. The external-link icon is from
  [Lucide](https://lucide.dev/) (`external-link`, v1.81.0); its ISC license is in
  `assets/LICENSE-lucide`.

The layout and `theme.js` (theme toggle, copy buttons) follow the Bo website.

## License

The website is released under the MIT license (see `LICENSE`), like tablemate. The fonts
keep their SIL Open Font License and the icon its ISC license, as included in `assets/`.
