# Impact report sources

Each year's report lives here as Markdown (`2025.md`, `2026.md`). `just report 2026` (or `uv run scripts/build_report.py 2026`) builds `../drafted/2026-annual-impact-report.html`, the page that goes on djangoproject.com. Edit the Markdown, not the HTML. A change made straight in the HTML is lost on the next build.

- `template.html` holds the page head, styles, present and print mode, and footer. Values in `{{...}}` come from the front matter at the top of each year's file.
- `cover.html` is the cover slide. `::: cover` drops it in, along with any TODO comment inside the block.

## Slides

Every slide is a `:::` block. Fences nest by adding a colon, so a block inside a `:::` block opens with `::::`, the next level with `:::::`, and so on. Each block closes with the same number of colons it opened with.

```
::: slide #grants .slide--2col     one slide; #id and extra classes
::: divider #financial-overview    full-screen title card (## heading)
::: contents                       the Contents slide, built from the headings
::: member #member-rob-hudson area="Code" photo="https://…" alt="Rob"
                                   one Member showcase slide (### name, then the story);
                                   use initials="CG" when there is no photo
:::: div green                     a column; `green` is the sticker panel, `white` is white
:::: div .grid .md:grid-cols-2     any div with classes
:::: metrics                       number boxes, one per line: - **30** releases
:::: profiles                      photo cards: - ![Jeff](photo-url) Jeff Triplett / **President**
                                   use (PP) in place of the photo for initials
:::: html                          raw HTML, passed through untouched
```

The first heading in a slide gets the `#` anchor link and the `<id>-heading` id. The Contents slide lists every slide and divider except the member slides.

## Inside a slide

Standard Markdown: headings, lists, links, `**bold**`, `*italic*`, `> quotes`, `---`. HTML works inline as usual, and `<!-- TODO -->` comments carry through to the page.

Put `{.class}` or `{#id .class}` on its own line just before a block to give it attributes, and right after a link for a button: `[Donate now](https://…){.button}`.

The highlights slide needs its `### Q1`… headings to keep the ids `highlights-q1`… (`{#highlights-q1}`), because present mode splits the slide into one slide per quarter by those ids.
