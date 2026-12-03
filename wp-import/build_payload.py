"""Turn the static site in site-deploy/ into an import payload for WordPress + Elementor.

Output: Local/app/public/wp-content/bct-import/payload.json, read by the
mu-plugin bct-setup.php. Re-run this after changing the static HTML, then hit
http://bavarian-christmas-trees.local/?bct_setup=content to re-import.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "site-deploy"
OUT = ROOT / "Local/app/public/wp-content/bct-import/payload.json"

FONT_URL = "/wp-content/themes/bavarian-christmas-trees/assets/fonts/"
UPLOAD_URL = "/wp-content/uploads/bct/"

PAGES = [
    # file, slug, title
    ("index.html", "home", "Home"),
    ("our-story.html", "our-story", "Our story"),
    ("community.html", "community", "In the community"),
    ("tree-care.html", "tree-care", "Tree care"),
    ("choose-your-tree.html", "choose-your-tree", "Choose your tree"),
    ("visit-contact.html", "visit-contact", "Visit & contact"),
]
SLUG = {f: ("/" if s == "home" else f"/{s}/") for f, s, _ in PAGES}


def design_vars():
    names = set()
    for f, _, _ in PAGES:
        names |= set(re.findall(r"(?<![\w-])--([a-zA-Z][\w-]*)", (SRC / f).read_text(encoding="utf-8")))
    return names


# Elementor uses custom properties such as --display, --text, --dir and --ease on its
# own elements, so the design's variables get a --bct- prefix to avoid collisions.
VAR_RE = None


def fix_urls(text):
    global VAR_RE
    if VAR_RE is None:
        names = sorted(design_vars(), key=len, reverse=True)
        VAR_RE = re.compile(r"(?<![\w-])--(" + "|".join(map(re.escape, names)) + r")(?![\w-])")
    text = VAR_RE.sub(r"--bct-\1", text)
    text = text.replace("assets/fonts/", FONT_URL)
    text = text.replace("assets/images/", UPLOAD_URL + "images/")
    text = text.replace("videos/", UPLOAD_URL + "videos/")

    def link(m):
        attr, file, frag = m.group(1), m.group(2), m.group(3) or ""
        return f'{attr}="{SLUG[file]}{frag}"'

    return re.sub(r'(href)="((?:index|our-story|community|tree-care|choose-your-tree|visit-contact)\.html)(#[^"]*)?"', link, text)


# Elementor's frontend.css styles bare elements inside .elementor:
#   .elementor a{box-shadow:none;text-decoration:none}
#   .elementor img{border:none;border-radius:0;box-shadow:none;height:auto;max-width:100%}
#   .elementor video,iframe,embed,object{border:none;line-height:1;margin:0;max-width:100%;width:100%}
# Those beat the design's own (lower-specificity) rules. We revert them, then re-emit
# every design declaration of those properties with a uniform specificity boost, so the
# design's cascade order is preserved and wins again.
SHIELD_BASE = (
    "{B} a{{box-shadow:revert;text-decoration:revert}}"
    "{B} img{{border:revert;border-radius:revert;box-shadow:revert;height:revert;max-width:revert}}"
    "{B} :is(embed,iframe,object,video){{border:revert;line-height:revert;margin:revert;max-width:revert;width:revert}}"
    "{B} figure{{margin:revert}}"
)
SHIELD_PROPS = re.compile(r"^(text-decoration[\w-]*|box-shadow|border[\w-]*|height|max-width|width|line-height|margin[\w-]*)$")
# Every design element sits inside an Elementor widget, so this prefix always matches
# and outranks Elementor rules such as .elementor-widget:not(..):not(..) figure{margin:0}.
BOOST = "body.bct-site .elementor .elementor-widget.elementor-widget-html"
SHIELD_BASE = SHIELD_BASE.format(B=BOOST)
HTML_LEVEL = re.compile(r"^(html|:root|\.intro|\.lit|\.menu-open)([.:\[][^\s>+~]*)?")


def boost_selector(sel):
    sel = sel.strip()
    if sel.startswith("body"):
        m = re.match(r"body(\S*)\s*(.*)", sel)
        return f"body.bct-site{m.group(1)} .elementor .elementor-widget.elementor-widget-html {m.group(2)}".strip() if m.group(2) else None
    m = HTML_LEVEL.match(sel)
    if m:
        rest = sel[m.end():].strip()
        return f"{m.group(0)} {BOOST} {rest}" if rest else None
    return f"{BOOST} {sel}"


def split_blocks(css):
    """Yield (prelude, body) for each top-level block of a CSS string."""
    i, n = 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            return
        depth, k = 1, j + 1
        while k < n and depth:
            depth += {"{": 1, "}": -1}.get(css[k], 0)
            k += 1
        yield css[i:j].strip(), css[j + 1 : k - 1]
        i = k


def shield_rules(css):
    out = []
    for prelude, body in split_blocks(css):
        if prelude.startswith("@media") or prelude.startswith("@supports"):
            inner = shield_rules(body)
            if inner:
                out.append(f"{prelude}{{{inner}}}")
        elif prelude.startswith("@"):
            continue
        else:
            decls = [d for d in body.split(";") if ":" in d and SHIELD_PROPS.match(d.split(":", 1)[0].strip())]
            sels = [s for s in (boost_selector(x) for x in prelude.split(",")) if s]
            if decls and sels:
                out.append(",".join(sels) + "{" + ";".join(d.strip() for d in decls) + "}")
    return "".join(out)


def shield(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    return css + "\n/* Elementor base-style shield (generated) */\n" + SHIELD_BASE + shield_rules(css)


def top_level_chunks(main_html):
    """Split <main> into its top-level sections plus any stray blocks between them."""
    chunks, depth, start, last = [], 0, 0, 0
    for t in re.finditer(r"<(/?)section\b", main_html):
        if t.group(1) == "":
            if depth == 0:
                between = main_html[last:t.start()].strip()
                if between:
                    chunks.append(between)
                start = t.start()
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                end = main_html.index(">", t.end()) + 1
                chunks.append(main_html[start:end].strip())
                last = end
    tail = main_html[last:].strip()
    if tail:
        chunks.append(tail)
    return chunks


def label(chunk):
    m = re.match(r'<(\w+)[^>]*class="([^"]+)"', chunk)
    if not m:
        return "Block"
    name = m.group(2).split()[0].replace("-", " ")
    return name[:1].upper() + name[1:]


def defer(js):
    """Page scripts originally ran at the end of <body>; the footer now renders
    after the page content, so wait for the DOM before running them."""
    return "document.addEventListener('DOMContentLoaded',function(){\n" + js.strip() + "\n});"


def page_payload(file, slug, title):
    s = (SRC / file).read_text(encoding="utf-8")
    head = s[: s.index("<body")]
    body = s[s.index("<body") :]

    css = re.search(r"<style[^>]*>(.*?)</style>", head, re.S).group(1)
    desc = re.search(r'<meta name="description" content="([^"]*)"', head).group(1)
    head_scripts = [b for b in re.findall(r"<script[^>]*>(.*?)</script>", head, re.S)]

    body_open = re.search(r"<body[^>]*>", body).end()
    pre_header = body[body_open : body.index("<header")].strip()
    main_html = re.search(r"<main>(.*)</main>", body, re.S).group(1)
    after_footer = body[body.index("</footer>") :]
    body_scripts = re.findall(r"<script[^>]*>(.*?)</script>", after_footer, re.S)

    blocks = []
    intro = "".join(f"<script>{j.strip()}</script>\n" for j in head_scripts)
    if intro or pre_header:
        blocks.append({"title": "Intro loader", "html": fix_urls(intro + pre_header)})
    for c in top_level_chunks(main_html):
        blocks.append({"title": label(c), "html": fix_urls(c)})

    scripts = "\n".join(f"<script>\n{defer(j)}\n</script>" for j in body_scripts)
    return {
        "slug": slug,
        "title": title,
        "description": desc,
        "css": shield(fix_urls(css)),
        "blocks": blocks,
        "scripts": fix_urls(scripts),
    }


def shared_parts():
    """Header and footer come from an inner page (links point at full URLs)."""
    s = (SRC / "our-story.html").read_text(encoding="utf-8")
    header = re.search(r"<header.*?</header>", s, re.S).group(0)
    footer = re.search(r"<footer.*?</footer>", s, re.S).group(0)
    after = s[s.index("</footer>") + len("</footer>") : s.index("</body>")]
    help_box = re.sub(r"<script.*?</script>", "", after, flags=re.S).strip()
    return {"header": fix_urls(header), "footer": fix_urls(footer + "\n" + help_box)}


def main():
    payload = {"pages": [page_payload(*p) for p in PAGES], **shared_parts()}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    for p in payload["pages"]:
        print(p["slug"], len(p["css"]), [b["title"] for b in p["blocks"]])


if __name__ == "__main__":
    main()
