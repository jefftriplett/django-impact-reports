#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown-it-py>=4", "mdit-py-plugins>=0.5", "pyyaml>=6"]
# ///
"""Build a DSF Annual Impact Report page from its Markdown source.

    uv run scripts/build_report.py 2026

Reads <year>/report.md with template/template.html and template/cover.html, and
writes <year>/<year>-annual-impact-report.html (CRLF, like the djangoproject.com
flatpage). See README.md for the format.
"""

import html
import re
import shlex
import sys
from pathlib import Path

import yaml
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "template"

GREEN = "bg-official-green text-official-white bg-stickers bg-cover bg-center bg-no-repeat"
PRESETS = {"green": GREEN, "white": "bg-official-white"}
METRICS_CLASSES = "grid md:grid-cols-3 gap-4"
PROFILES_CLASSES = "mt-[5vh] grid md:grid-cols-2 xl:grid-cols-3 gap-8"
MEMBER_PHOTO_STYLE = (
    "width:min(70%,320px);height:auto;aspect-ratio:1;object-fit:cover;border-radius:50%;margin:12vh auto 0"
)
MEMBER_INITIALS_STYLE = (
    "width:min(70%,320px);height:auto;aspect-ratio:1;font-size:4rem;margin:12vh auto 0;"
    "display:flex;background:rgba(255,255,255,.15)"
)

md = MarkdownIt("commonmark", {"html": True, "typographer": False})


class Block:
    def __init__(self, kind, args, line):
        self.kind, self.args, self.line = kind, args, line
        self.children = []  # str (markdown text) or Block


def parse_args(text):
    """`#id .class key="value" word` -> (id, [classes], {key: value}, [words])."""
    ident, classes, attrs, words = None, [], {}, []
    for token in shlex.split(text):
        if token.startswith("#"):
            ident = token[1:]
        elif token.startswith("."):
            classes.append(token[1:])
        elif "=" in token:
            key, _, value = token.partition("=")
            attrs[key] = value
        else:
            words.append(token)
    return ident, classes, attrs, words


def parse_blocks(lines):
    """Split the body into nested ::: blocks. A block closes on a line with the same number of colons."""
    root = Block("root", "", 0)
    stack = [(root, 0)]
    buf = []

    def flush():
        if buf:
            stack[-1][0].children.append("\n".join(buf))
            buf.clear()

    for number, line in enumerate(lines, 1):
        opener = re.match(r"^(:{3,})\s*([a-z]+)\b(.*)$", line)
        closer = re.match(r"^(:{3,})\s*$", line)
        if closer and len(closer.group(1)) == stack[-1][1]:
            flush()
            stack.pop()
        elif opener:
            flush()
            block = Block(opener.group(2), opener.group(3).strip(), number)
            stack[-1][0].children.append(block)
            stack.append((block, len(opener.group(1))))
        else:
            buf.append(line)
    flush()
    if len(stack) != 1:
        block = stack[-1][0]
        sys.exit(f"Unclosed ::: {block.kind} block opened on line {block.line}")
    return root


def render_markdown(text):
    """Render Markdown, applying `{#id .class key=value}` lines to the block that follows them."""
    pending = []

    def mark(match):
        pending.append(match.group(1))
        return f"<!--attrs:{len(pending) - 1}-->"

    text = re.sub(r"^\{([^}\n]+)\}[ \t]*$", mark, text, flags=re.M)
    out = md.render(text)

    def apply(match):
        ident, classes, attrs, _ = parse_args(pending[int(match.group(1))])
        extra = ""
        if ident:
            extra += f' id="{ident}"'
        if classes:
            extra += f' class="{" ".join(classes)}"'
        for key, value in attrs.items():
            extra += f' {key}="{html.escape(value)}"'
        return f"<{match.group(2)}{extra}{match.group(3)}>"

    out = re.sub(r"<!--attrs:(\d+)-->\n?<(\w+)([^>]*?)\s*/?>", apply, out)
    return link_attrs(out)


def link_attrs(out):
    """`[label](url){.button .mb-0}` puts the classes on the link."""

    def apply(match):
        _, classes, attrs, _ = parse_args(match.group(3))
        extra = f' class="{" ".join(classes)}"' if classes else ""
        for key, value in attrs.items():
            extra += f' {key}="{html.escape(value)}"'
        return f"{match.group(1)}{extra}>{match.group(2)}</a>"

    return re.sub(r'(<a href="[^"]*")>((?:(?!</a>).)*)</a>\{(\.[^}\n]+)\}', apply, out)


def render_inline(text):
    return link_attrs(md.renderInline(text))


def list_items(text):
    return [m.group(1) for m in re.finditer(r"^- (.+)$", text, flags=re.M)]


def text_of(block):
    return "\n".join(c for c in block.children if isinstance(c, str))


def render_children(block, ctx):
    return "".join(render_markdown(c) if isinstance(c, str) else render_block(c, ctx) for c in block.children)


def add_heading_id(inner, ident, anchor):
    """Give the slide's first heading its `<id>-heading` id, with the # anchor link just before it."""
    match = re.search(r"<h([1-6])((?:\s[^>]*)?)>", inner)
    if not match:
        sys.exit(f"Slide #{ident} has no heading")
    attrs = match.group(2)
    if " id=" not in attrs:
        attrs = f' id="{ident}-heading"' + attrs
    link = (
        f'<a href="#{ident}" aria-describedby="{ident}-heading" class="anchor" aria-label="Anchor">#</a>\n'
        if anchor
        else ""
    )
    return inner[: match.start()] + link + f"<h{match.group(1)}{attrs}>" + inner[match.end() :]


def section(ident, classes, inner):
    return f'<section class="{classes}" id="{ident}" aria-labelledby="{ident}-heading">\n{inner}</section>\n'


def render_block(block, ctx):
    ident, classes, attrs, words = parse_args(block.args)
    kind = block.kind

    if kind == "cover":
        return ctx["cover"].replace("{{todo}}", render_children(block, ctx)).replace("{{title}}", ctx["title"])

    if kind == "contents":
        return "<!--contents-->\n"

    if kind == "slide":
        inner = add_heading_id(render_children(block, ctx), ident, anchor=True)
        return section(ident, " ".join(["slide", *classes]), inner)

    if kind == "divider":
        inner = add_heading_id(render_children(block, ctx), ident, anchor=False)
        return section(ident, "slide slide--cover justify-center text-center", inner)

    if kind in ("div", "column"):
        cls = " ".join([PRESETS[w] for w in words if w in PRESETS] + classes)
        open_tag = f'<div class="{cls}">' if cls else "<div>"
        return f"{open_tag}\n{render_children(block, ctx)}</div>\n"

    if kind == "metrics":
        cls = " ".join(classes) or METRICS_CLASSES
        boxes = ""
        for item in list_items(text_of(block)):
            m = re.match(r"\*\*(.+?)\*\*\s+(.*)$", item)
            if not m:
                sys.exit(f"metrics item needs '**number** label': {item}")
            boxes += (
                f'<div class="project-metric">\n<p><strong class="metric-number">{render_inline(m.group(1))}</strong> '
                f"{render_inline(m.group(2))}</p>\n</div>\n"
            )
        return f'<div class="metrics {cls}">\n{boxes}</div>\n'

    if kind == "profiles":
        cls = " ".join(classes) or PROFILES_CLASSES
        cards = ""
        for item in list_items(text_of(block)):
            photo = re.match(r"!\[([^\]]*)\]\(([^)\s]+)\)\s*(.*)$", item)
            initials = re.match(r"\(([^)]+)\)\s*(.*)$", item)
            if photo:
                alt, src, rest = photo.groups()
                pic = f'<img width="80" height="80" loading="lazy" src="{src}" alt="{html.escape(alt)}">'
            elif initials:
                text, rest = initials.groups()
                pic = f'<span class="profile-initials" aria-hidden="true">{text}</span>'
            else:
                sys.exit(f"profiles item needs ![alt](photo) or (initials): {item}")
            label = " <br>".join(render_inline(part.strip()) for part in rest.split(" / "))
            cards += f'<div class="profile">{pic}<p>{label}</p></div>\n'
        return f'<div class="{cls}">\n{cards}</div>\n'

    if kind == "member":
        body = render_children(block, ctx)
        m = re.search(r"<h3>(.*?)</h3>\n?", body)
        if not m:
            sys.exit(f"member #{ident} needs a ### name heading")
        name, body = m.group(1), body[: m.start()] + body[m.end() :]
        if "photo" in attrs:
            pic = (
                f'<img src="{attrs["photo"]}" alt="{html.escape(attrs.get("alt", ""))}" width="320" height="320" '
                f'loading="lazy" style="{MEMBER_PHOTO_STYLE}">'
            )
        else:
            pic = (
                f'<span class="profile-initials" style="{MEMBER_INITIALS_STYLE}">{attrs["initials"]}</span>'
                "<!-- TODO: photo needed. -->"
            )
        inner = (
            "<div>\n"
            f'<a href="#{ident}" aria-describedby="{ident}-heading" class="anchor" aria-label="Anchor">#</a>\n'
            f'<p class="mb-0"><strong>{html.escape(attrs.get("area", "Individual Members showcase"), quote=False)}</strong></p>\n'
            f'<h3 id="{ident}-heading">{name}</h3>\n'
            f"{body}</div>\n"
            f'<div class="{GREEN}">\n{pic}\n</div>\n'
        )
        return section(ident, "slide slide--2col", inner)

    if kind == "html":
        return text_of(block).strip("\n") + "\n"

    sys.exit(f"Unknown block ::: {kind} on line {block.line}")


def contents(main):
    """The contents slide lists every slide and divider, except contents itself and the member slides."""
    items = []
    for m in re.finditer(r'<section class="([^"]*)" id="([^"]+)"[^>]*>(.*?)</section>', main, re.S):
        classes, ident, body = m.groups()
        if ident == "contents" or ident.startswith("member-"):
            continue
        heading = re.search(r"<h[23][^>]*>(.*?)</h[23]>", body, re.S)
        title = html.unescape(re.sub(r"<[^>]+>", "", heading.group(1))).strip()
        group = ' class="toc-group"' if "slide--cover" in classes else ""
        items.append(f'<li{group}><a href="#{ident}">{html.escape(title, quote=False)}</a></li>\n')
    return (
        '<section class="slide justify-center" id="contents" aria-labelledby="contents-heading">\n'
        '<h2 id="contents-heading">Contents</h2>\n<ol class="toc">\n' + "".join(items) + "</ol>\n</section>\n"
    )


def divider_lists(main):
    """Add a slide--divider class and a list of the slides in its section to each divider (themed reports only)."""
    sections = list(re.finditer(r'<section class="([^"]*)" id="([^"]+)"[^>]*>(.*?)</section>', main, re.S))
    lists, current = {}, None
    for m in sections:
        classes, ident, body = m.groups()
        if "slide--cover" in classes:
            current = lists.setdefault(ident, [])
        elif current is not None and ident != "contents" and not ident.startswith("member-"):
            heading = re.search(r"<h[23][^>]*>(.*?)</h[23]>", body, re.S)
            if heading:
                title = re.sub(r"<[^>]+>", "", heading.group(1)).strip()
                current.append(f'<li><a href="#{ident}">{title}</a></li>')

    def apply(m):
        classes, ident, body = m.groups()
        if ident not in lists:
            return m.group(0)
        items = "".join(lists[ident])
        out = m.group(0).replace(f'class="{classes}"', f'class="{classes} slide--divider"', 1)
        return out.replace("</section>", f'<ul class="divider-list">{items}</ul>\n</section>', 1) if items else out

    return re.sub(r'<section class="([^"]*)" id="([^"]+)"[^>]*>(.*?)</section>', apply, main, flags=re.S)


# Reports from before this repo. They are on djangoproject.com but have no year folder here.
OLDER_REPORTS = ["2013"]


def build(year):
    if int(year) <= 2024:
        sys.exit("2024 and earlier are published as-is and are never rebuilt. See 2024/published.md.")
    src = (ROOT / year / "report.md").read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", src, re.S)
    if not m:
        sys.exit("The Markdown source needs YAML front matter between --- lines")
    meta = yaml.safe_load(m.group(1))
    template = (TEMPLATES / "template.html").read_text(encoding="utf-8")
    cover = (TEMPLATES / "cover.html").read_text(encoding="utf-8")
    tree = parse_blocks(src[m.end() :].split("\n"))
    stray = [c for c in tree.children if isinstance(c, str) and c.strip() and not c.strip().startswith("<!--")]
    if stray:
        sys.exit(f"Text outside a ::: block: {stray[0][:80]!r}")
    ctx = {"title": meta["title"], "cover": cover}
    main = "\n".join(render_block(c, ctx) for c in tree.children if isinstance(c, Block))
    main = main.replace("<!--contents-->\n", contents(main))
    # `theme: <name>` in the front matter adds a theme-<name> class to <html> for the CSS in the template.
    theme = meta.pop("theme", None)
    if theme:
        main = divider_lists(main)
    page = template.replace("{{main}}", main)
    if theme:
        page = page.replace('<html lang="en">', f'<html lang="en" class="theme-{theme}">', 1)
    meta.setdefault("year", year)
    # Link every earlier report, newest first: each year folder before this one, plus the
    # reports that have no folder here (the list on https://www.djangoproject.com/foundation/records/).
    past = {y: f"{y} Annual Report" for y in OLDER_REPORTS}
    past |= {p.name: f"{p.name} Annual Impact Report" for p in ROOT.iterdir() if p.is_dir() and p.name.isdigit()}
    links = ", ".join(
        f'<a href="https://www.djangoproject.com/foundation/reports/{y}/">{name}</a>'
        for y, name in sorted(past.items(), reverse=True)
        if int(y) < int(year)
    )
    page = page.replace("{{past_reports}}", f'<p class="past-reports">Past reports: {links}</p>\n' if links else "")
    # `wip: true` in the front matter adds the draft banner. Delete the line when the report is final.
    if meta.pop("wip", False):
        banner = (
            '<div id="wip-banner" role="note" tabindex="0"><strong>DRAFT · WIP</strong>'
            "<span> This report is a work in progress. Text, figures and photos can change before it is final.</span></div>\n"
        )
        page = page.replace("<main>", banner + "<main>", 1)
    for key, value in meta.items():
        page = page.replace("{{" + key + "}}", html.escape(str(value)))
    leftover = re.findall(r"\{\{\w+\}\}", page)
    if leftover:
        sys.exit(f"Template placeholders with no value in the front matter: {sorted(set(leftover))}")
    out = ROOT / year / f"{year}-annual-impact-report.html"
    out.write_text(page.replace("\r\n", "\n").replace("\n", "\r\n"), encoding="utf-8", newline="")
    print(f"Built {out.relative_to(ROOT)}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    build(sys.argv[1])
