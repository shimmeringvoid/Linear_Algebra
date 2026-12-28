#!/usr/bin/env python3
"""Build the course web pages from the lecture notes, exercises and labs.

    python3 tools/build_site.py            # write index.html and one page per chapter
    python3 tools/build_site.py --check    # build everything in memory, report problems, write nothing

The pages are generated; edit the sources and run this again:

    lectures/*.md                    the notes, one chapter per file, one section per "## 1.1 ..." heading
    exercises/*.md                   problems and their solutions, paired by number
    worked_examples/*.md             the exam-style examples (each also appears on its chapter's page)
    labs/*_solution.ipynb            the Python labs (their output is kept by tools/run_labs.py)
    figures/*.svg                    drawn by tools/make_figures.py
    tools/site_data.py               chapter introductions, which lab goes where, which statements are boxed
    assets/                          the stylesheet, the page script, KaTeX
    assets/social-card.jpg           the picture a link preview shows when the home page is shared

Needs:  pip install markdown-it-py beautifulsoup4
"""
from __future__ import annotations

import glob
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from bs4 import BeautifulSoup, NavigableString, Tag  # noqa: E402
from markdown_it import MarkdownIt  # noqa: E402
from markdown_it.token import Token  # noqa: E402

import github_math  # noqa: E402
import site_data as SD  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH = f'https://github.com/{SD.REPO}'
COLAB = f'https://colab.research.google.com/github/{SD.REPO}/blob/{SD.BRANCH}'
PROBLEMS: list[str] = []          # what --check reports


def warn(msg: str) -> None:
    PROBLEMS.append(msg)


def read(*parts: str) -> str:
    with open(os.path.join(ROOT, *parts), encoding='utf-8') as fh:
        return fh.read()


esc = html.escape

# =============================================================================
# Markdown -> HTML
# =============================================================================

MD = MarkdownIt('commonmark', {'typographer': True, 'html': False}).enable(['table', 'strikethrough', 'smartquotes'])


def _math_tokens(tokens: list[Token]) -> None:
    """Turn the two GitHub forms of mathematics into elements that KaTeX will fill:
    a fenced ```math block is a displayed formula, and a code span written $`...`$ is an inline one."""
    for tok in tokens:
        if tok.type == 'fence' and tok.info.strip() == 'math':
            tok.type = 'html_block'
            tok.content = f'<div class="eq"><div class="tex display">{esc(tok.content.strip(), quote=False)}</div></div>\n'
        elif tok.type == 'inline' and tok.children:
            kids, out, i = tok.children, [], 0
            while i < len(kids):
                kid = kids[i]
                if (kid.type == 'code_inline' and out and out[-1].type == 'text' and out[-1].content.endswith('$')
                        and i + 1 < len(kids) and kids[i + 1].type == 'text' and kids[i + 1].content.startswith('$')):
                    out[-1].content = out[-1].content[:-1]
                    kids[i + 1].content = kids[i + 1].content[1:]
                    span = Token('html_inline', '', 0)
                    span.content = f'<span class="tex">{esc(kid.content, quote=False)}</span>'
                    out.append(span)
                else:
                    out.append(kid)
                i += 1
            tok.children = out


def md_html(text: str) -> str:
    tokens = MD.parse(text)
    _math_tokens(tokens)
    return MD.renderer.render(tokens, MD.options, {})


def md_inline(text: str) -> str:
    """One line of Markdown (a heading, a title) as inline HTML."""
    out = md_html(text).strip()
    if out.startswith('<p>') and out.endswith('</p>'):
        out = out[3:-4]
    return out


def soup_of(markup: str) -> BeautifulSoup:
    return BeautifulSoup(markup, 'html.parser')


def text_of(markup: str) -> str:
    """Plain text of a piece of inline HTML, with formulas left as their TeX."""
    return soup_of(markup).get_text()


def slug(text: str) -> str:
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')


# ---------- tidying the HTML that Markdown produced ----------

PART_RE = re.compile(r'^\s*\(([a-z]|[ivx]+|\d+)\)\s')


def new_tag(soup: BeautifulSoup, name: str, cls: str | None = None, **attrs) -> Tag:
    tag = soup.new_tag(name)
    if cls:
        tag['class'] = cls.split()
    for k, v in attrs.items():
        tag[k.replace('_', '-')] = v
    return tag


def significant(node) -> list:
    return [c for c in node.children if not (isinstance(c, NavigableString) and not c.strip())]


def box_kind(label: str) -> str:
    for kind, words in SD.BOX_KINDS:
        if any(w.lower() in label.lower() for w in words):
            return kind
    return ''


def polish(soup: BeautifulSoup, figures: bool = True) -> None:
    """Rewrite plain Markdown output into the elements the stylesheet knows."""
    # a formula alone in its paragraph, written in display style, is a displayed formula
    for p in soup.find_all('p'):
        kids = significant(p)
        if len(kids) == 1 and isinstance(kids[0], Tag) and 'tex' in (kids[0].get('class') or []):
            tex = kids[0].get_text()
            if tex.lstrip().startswith('\\displaystyle'):
                eq = new_tag(soup, 'div', 'eq')
                inner = new_tag(soup, 'div', 'tex display')
                inner.string = tex.lstrip()[len('\\displaystyle'):].strip()
                eq.append(inner)
                p.replace_with(eq)

    # blockquote -> callout box, labelled by its bold lead-in
    for bq in soup.find_all('blockquote'):
        bq.name = 'div'
        label, kind = 'Note', ''
        first = bq.find('p')
        lead = first.find('strong') if first else None
        if lead and significant(first) and significant(first)[0] is lead:
            label = lead.get_text().strip().rstrip(':.').strip()
            kind = box_kind(label)
            named = re.match(r'^([^()]+?)\s*\((.+)\)$', label)        # "Theorem (Rank–Nullity)" -> "Theorem · Rank–Nullity"
            if named:
                label = f'{named.group(1)} · {named.group(2)}'
            lead.extract()
            if first.contents and isinstance(first.contents[0], NavigableString):
                first.contents[0].replace_with(first.contents[0].lstrip(' :'))
            if not first.get_text().strip() and not first.find(True):
                first.decompose()
        bq['class'] = ['box'] + ([kind] if kind else [])
        tag = new_tag(soup, 'span', 'tag')
        tag.string = label
        bq.insert(0, tag)

    # tables scroll sideways on a narrow screen instead of breaking the page
    for table in soup.find_all('table'):
        table['class'] = ['zoo']
        wrap = new_tag(soup, 'div', 'tablewrap')
        table.replace_with(wrap)
        wrap.append(table)

    # code listings
    for pre in soup.find_all('pre'):
        code = pre.find('code')
        if not code or pre.find_parent(class_='code'):
            continue
        lang = next((c[9:] for c in (code.get('class') or []) if c.startswith('language-')), '')
        del code['class']
        block = new_tag(soup, 'div', 'code')
        bar = new_tag(soup, 'div', 'code-bar')
        name = new_tag(soup, 'span', 'fname')
        name.append(new_tag(soup, 'b'))
        name.b.string = lang or 'text'
        btn = new_tag(soup, 'button', 'copy', type='button')
        btn.string = 'Copy'
        bar.append(name)
        bar.append(btn)
        pre.replace_with(block)
        block.append(bar)
        block.append(pre)

    # a picture followed by its "Figure." line -> a captioned figure on a board
    if figures:
        for img in soup.find_all('img'):
            src = img.get('src', '')
            if not src.endswith('.svg') or '/figures/' not in '/' + src:
                continue
            name = os.path.basename(src)[:-4]
            holder = img.parent if img.parent.name == 'p' and len(significant(img.parent)) == 1 else None
            fig = new_tag(soup, 'figure', data_live=name)
            board = new_tag(soup, 'div', 'board plot wide', data_fig=name)
            fig.append(board)
            target = holder or img
            cap = target.find_next_sibling()
            if cap is not None and cap.name == 'p':
                kids = significant(cap)
                if len(kids) == 1 and isinstance(kids[0], Tag) and kids[0].name == 'em' and kids[0].get_text().startswith('Figure.'):
                    caption = new_tag(soup, 'figcaption')
                    em = kids[0]
                    if em.contents and isinstance(em.contents[0], NavigableString):
                        em.contents[0].replace_with(re.sub(r'^Figure\.\s*', '', str(em.contents[0])))
                    for child in list(em.contents):
                        caption.append(child.extract())
                    fig.append(caption)
                    cap.decompose()
            target.replace_with(fig)

    # numbered steps that Markdown split apart (a displayed formula at the left margin ends
    # a list) are one list again: what stands between step 2 and step 3 belongs to step 2
    def is_block(node, names=('ul', 'p')):
        return isinstance(node, Tag) and (node.name in names or 'eq' in (node.get('class') or []))

    for lst in soup.find_all('ol'):
        if lst.parent is None:
            continue
        merged = False
        while True:
            between, nxt = [], lst.next_sibling
            while nxt is not None and ((isinstance(nxt, NavigableString) and not nxt.strip()) or is_block(nxt)):
                between.append(nxt)
                nxt = nxt.next_sibling
            items = lst.find_all('li', recursive=False)
            if not items:
                break
            if (isinstance(nxt, Tag) and nxt.name == 'ol' and any(isinstance(x, Tag) for x in between)
                    and int(nxt.get('start', 1)) == int(lst.get('start', 1)) + len(items)):
                for node in between:
                    items[-1].append(node.extract())
                for li in nxt.find_all('li', recursive=False):
                    lst.append(li.extract())
                nxt.decompose()
                merged = True
                continue
            # the last step keeps the formulas and sub-steps that follow it
            while between and not is_block(between[-1], ('ul',)):
                between.pop()
            if between and (merged or items[-1].get_text().rstrip().endswith(':')):
                for node in between:
                    items[-1].append(node.extract())
            break

    # a list that Markdown split around a displayed formula is one list again
    for lst in soup.find_all(['ol', 'ul']):
        if lst.parent is None:
            continue
        while True:
            between, nxt = [], lst.next_sibling
            while nxt is not None and ((isinstance(nxt, NavigableString) and not nxt.strip())
                                       or (isinstance(nxt, Tag) and 'eq' in (nxt.get('class') or []))):
                between.append(nxt)
                nxt = nxt.next_sibling
            if not (isinstance(nxt, Tag) and nxt.name == lst.name and any(isinstance(b, Tag) for b in between)):
                break
            items = lst.find_all('li', recursive=False)
            if lst.name == 'ol':
                start = int(lst.get('start', 1))
                if int(nxt.get('start', 1)) != start + len(items):
                    break
            last = items[-1]
            for node in between:
                last.append(node.extract())
            for li in nxt.find_all('li', recursive=False):
                lst.append(li.extract())
            nxt.decompose()

    # lists of lettered parts, (a) (b) (c), carry their own labels: no bullets
    for ul in soup.find_all('ul'):
        items = ul.find_all('li', recursive=False)
        if items and all(PART_RE.match(li.get_text()) for li in items):
            ul['class'] = ['parts']

    # a parenthetical remark set wholly in italics reads as an aside
    for p in soup.find_all('p'):
        kids = significant(p)
        if len(kids) == 1 and isinstance(kids[0], Tag) and kids[0].name == 'em' and kids[0].get_text().startswith('('):
            p['class'] = ['aside']


def fragment(md_text: str, figures: bool = True) -> BeautifulSoup:
    soup = soup_of(md_html(md_text))
    polish(soup, figures)
    return soup


# =============================================================================
# Figures
# =============================================================================

_SVG: dict[str, str] = {}


def inline_svg(name: str, suffix: str = '', decorative: bool = False) -> str:
    """A drawn figure as inline SVG: styled by the page, and able to draw itself in."""
    if name not in _SVG:
        path = os.path.join(ROOT, 'figures', name + '.svg')
        if not os.path.exists(path):
            warn(f'figure not found: figures/{name}.svg')
            _SVG[name] = ''
        else:
            svg = read('figures', name + '.svg')
            svg = re.sub(r'<style>.*?</style>', '', svg, flags=re.S)
            svg = re.sub(r'\s(width|height)="[\d.]+"', '', svg, count=2)
            _SVG[name] = svg.strip()
    svg = _SVG[name]
    if suffix:
        svg = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{m.group(1)}{suffix}"', svg)
        svg = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{m.group(1)}{suffix})', svg)
    if decorative:
        svg = re.sub(r'<title>.*?</title>', '', svg, count=1, flags=re.S)
        svg = svg.replace('role="img"', 'aria-hidden="true"', 1)
    return svg


def place_figures(markup: str) -> str:
    """Fill each empty board with its drawing (done on the final text, so the SVG is not re-parsed)."""
    def fill(m):
        return m.group(0)[:-6] + inline_svg(m.group(1)) + '</div>'
    return re.sub(r'<div class="board plot wide" data-fig="([^"]+)"></div>', fill, markup)


# =============================================================================
# Lectures
# =============================================================================

META_RE = re.compile(r'^\*\*(Course|Author|License|Repository):\*\*')


def strip_front(text: str) -> tuple[str, str]:
    """Split a lecture file into its title line and its body, dropping the course/author/licence lines."""
    lines = text.split('\n')
    title = ''
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].startswith('# '):
        title = lines[i][2:].strip()
        i += 1
    body = [ln for ln in lines[i:] if not META_RE.match(ln)]
    return title, '\n'.join(body)


def restructure(soup: BeautifulSoup, sid: str, top: int) -> None:
    """Headings of a lecture section: `top`-level ones become sub-headings, the next level
    become example blocks or minor headings; rules between them are dropped."""
    for hr in soup.find_all('hr'):
        hr.decompose()
    sub, minor = f'h{top}', f'h{top + 1}'
    for h in soup.find_all(sub):
        h.name = 'h3'
        h['class'] = ['sub']
        first = h.contents[0] if h.contents else None
        m = re.match(r'^(\d+)\.\s+', str(first)) if isinstance(first, NavigableString) else None
        if m:
            first.replace_with(str(first)[m.end():])
            num = new_tag(soup, 'span', 'n')
            num.string = m.group(1)
            h.insert(0, num)
            h['id'] = f'{sid}-{m.group(1)}'
    for h in soup.find_all(minor):
        h.name = 'h4'
        first = h.contents[0] if h.contents else None
        m = re.match(r'^(Example(?:\s+\d+)?)\s*[:.]?\s*', str(first)) if isinstance(first, NavigableString) else None
        if m:
            first.replace_with(str(first)[m.end():])
            num = new_tag(soup, 'span', 'n')
            num.string = m.group(1)
            h.insert(0, num)
            # the example runs to the next heading
            block = new_tag(soup, 'div', 'ex')
            node = h.next_sibling
            h.replace_with(block)
            block.append(h)
            while node is not None and not (isinstance(node, Tag) and node.name in ('h3', 'h4', sub, minor)):
                nxt = node.next_sibling
                block.append(node.extract())
                node = nxt


def apply_boxes(soup: BeautifulSoup, filename: str, sec: str = '') -> None:
    """Set off the statements listed in site_data.BOXES."""
    for (fname, needle), (kind, label, count) in SD.BOXES.items():
        if fname != filename:
            continue
        if needle.startswith('§'):          # the opening of a section rather than a heading inside it
            if needle[1:] != sec:
                continue
            head = None
            node = next((c for c in soup.children if isinstance(c, Tag) and c.name != 'hr'), None)
        else:
            head = next((h for h in soup.find_all(['h2', 'h3', 'h4']) if needle in h.get_text()), None)
            if head is None:
                if not sec:
                    warn(f'box: no heading containing {needle!r} in {filename}')
                continue
            node = head.next_sibling
        box = new_tag(soup, 'div', 'box' + (f' {kind}' if kind else ''))
        tag = new_tag(soup, 'span', 'tag')
        tag.string = label
        box.append(tag)
        anchor, taken = node, 0
        if anchor is not None:
            anchor.insert_before(box)
        while node is not None and taken < count:
            nxt = node.next_sibling
            if isinstance(node, Tag):
                if node.name in ('h2', 'h3', 'h4', 'hr') or node.find('img'):
                    break
                taken += 1
            box.append(node.extract())
            node = nxt
        if taken < count:
            warn(f'box: only {taken} of {count} blocks for {needle!r} in {filename}')


def figures_in(soup: BeautifulSoup) -> list[tuple[str, str]]:
    """(name, caption html) of each figure in a piece of a page."""
    out = []
    for fig in soup.find_all('figure'):
        if fig.get('data-live'):
            cap = fig.find('figcaption')
            out.append((fig['data-live'], cap.decode_contents() if cap else ''))
    return out


def chapter_title(ch: dict) -> str:
    """The chapter's title as Markdown (it may hold a formula), read from its lecture file."""
    first = read('lectures', ch['file']).split('\n', 1)[0]
    m = re.match(r'^#\s*Chapter \d+:\s*(.*)$', first)
    return m.group(1).strip() if m else first.lstrip('# ').strip()


def lecture_sections(ch: dict) -> list[dict]:
    """The sections of one chapter: [{'sec': '1.3', 'id': 's1-3', 'title': html, 'body': html, 'figs': [...]}]."""
    name = ch['file']
    _, body = strip_front(read('lectures', name))
    parts = re.split(r'(?m)^## +', body)
    if parts[0].strip(' \n-'):
        warn(f'{name}: text before the first section is not shown')
    out = []
    for part in parts[1:]:
        head, _, rest = part.partition('\n')
        m = re.match(r'^(\d+\.\d+)\s+(.*)$', head.strip())
        if not m:
            warn(f'{name}: section heading without a number: {head[:50]}')
            continue
        sec, sid = m.group(1), 's' + m.group(1).replace('.', '-')
        soup = soup_of(md_html(rest))
        apply_boxes(soup, name, sec)
        polish(soup)
        restructure(soup, sid, 3)
        out.append({'sec': sec, 'id': sid, 'title': md_inline(m.group(2)), 'body': str(soup), 'figs': figures_in(soup)})
    return out


# =============================================================================
# Exercises
# =============================================================================

NUM_RE = re.compile(r'^(\d+)\.(?:[ \t]+|$)')


def numbered_items(lines: list[str]) -> list[tuple[int, str]]:
    """Split text into its top-level numbered items; each item's text is de-indented."""
    items, cur, width = [], None, 0
    for line in lines:
        m = NUM_RE.match(line)
        if m:
            cur = [line[m.end():]]
            width = len(m.group(0)) if line[m.end():] else len(m.group(1)) + 2
            items.append((int(m.group(1)), cur))
            continue
        if cur is None:
            continue
        lead = len(line) - len(line.lstrip(' '))
        cur.append(line[min(lead, width):] if lead >= 3 else line)
    return [(n, '\n'.join(body).strip('\n')) for n, body in items]


SOL_RE = re.compile(r'^#{2,4}[ \t]+Exercise[ \t]+(\d+)[ \t]*$')


def solution_items(lines: list[str]) -> list[tuple[int, str]]:
    """Split a solutions file into its solutions.

    Each solution starts at a heading of its own, `### Exercise 7`, and runs to the next heading of any kind (the
    section headings that group the solutions belong to none of them).  A file with no such headings is in the
    older form, one numbered item for each solution, and is read as a numbered list.
    """
    if not any(SOL_RE.match(line) for line in lines):
        return numbered_items(lines)
    items, cur, fenced = [], None, False
    for line in lines:
        if line.startswith('```'):
            fenced = not fenced
        elif not fenced and line.startswith('#'):
            m = SOL_RE.match(line)
            cur = [] if m else None
            if m:
                items.append((int(m.group(1)), cur))
            continue
        if cur is not None:
            cur.append(line)
    return [(n, '\n'.join(body).strip('\n')) for n, body in items]


def exercises(ch: dict, section_ids: set[str]) -> str:
    """The exercises of a chapter with their solutions, in groups: one for each `## Section 1.2: Title` heading."""
    base = f'ch{ch["no"]:02d}'
    ex_path = os.path.join(ROOT, 'exercises', base + '_exercises.md')
    so_path = os.path.join(ROOT, 'exercises', base + '_solutions.md')
    if not os.path.exists(ex_path):
        return ''
    ex_lines = open(ex_path, encoding='utf-8').read().split('\n')
    found = solution_items(open(so_path, encoding='utf-8').read().split('\n')) if os.path.exists(so_path) else []
    solutions = dict(found)
    for num in sorted({n for n, _ in found if sum(1 for m, _ in found if m == n) > 1}):
        warn(f'{base}: solution {num} appears more than once')

    groups = [[None, []]]                      # (heading or None, lines)
    for line in ex_lines:
        if line.startswith('# '):
            continue
        if line.startswith('## '):
            groups.append([line[3:].strip(), []])
            continue
        groups[-1][1].append(line)

    parts, total, used = [], 0, set()
    for heading, lines in groups:
        items = numbered_items(lines)
        first = next((i for i, ln in enumerate(lines) if NUM_RE.match(ln)), len(lines))
        intro = '\n'.join(lines[:first]).strip()
        if not items and not intro:
            continue
        if heading:
            m = re.match(r'^Section (\d+\.\d+):\s*(.*?)\s*$', heading)
            sec, title = (m.group(1), m.group(2)) if m else ('', heading)
            meta = []
            if sec:
                sid = 's' + sec.replace('.', '-')
                meta.append(f'<a href="#{sid}">§{sec}</a>' if sid in section_ids else f'§{sec}')
            if items:
                lo, hi = items[0][0], items[-1][0]
                meta.append(f'Exercise {lo}' if lo == hi else f'Exercises {lo}–{hi}')
            parts.append(f'<div class="exgroup">\n  <h3>{md_inline(title)}</h3>\n  <p class="exmeta">{" · ".join(meta)}</p>\n</div>')
        if intro:
            parts.append(f'<p class="exnote">{md_inline(intro)}</p>')
        for num, body in items:
            total += 1
            if num in used:
                warn(f'{base}: exercise {num} appears more than once')
            used.add(num)
            prob = [f'<div class="prob" id="ex{num}">',
                    f'  <div class="prob-head"><span class="pn">Exercise {num}</span></div>',
                    f'  <div class="prob-body">{fragment(body, figures=False)}</div>']
            if num in solutions and solutions[num].strip():
                prob.append(f'  <details><summary>Show solution</summary>\n    <div class="sol">{fragment(solutions[num], figures=False)}</div>\n  </details>')
            else:
                warn(f'{base}: exercise {num} has no solution')
            prob.append('</div>')
            parts.append('\n'.join(prob))
    for num in sorted(set(solutions) - used):
        warn(f'{base}: solution {num} has no exercise')
    if not total:
        return ''
    count = {1: 'One problem', 2: 'Two problems', 3: 'Three problems', 4: 'Four problems'}.get(total, f'{total} problems')
    grouped = ', grouped by section' if any(h for h, _ in groups[1:]) else ''
    head = ('<section class="section" id="exercises">\n<div class="measure">\n<div class="sec-no">Exercises</div>\n'
            f'<h2>Exercises</h2>\n<p>{count} on this chapter{grouped}. Work each one before opening its solution; '
            'every solution is worked in full.</p>\n'
            '<div class="solbar"><button type="button" aria-pressed="false">Show every solution</button></div>\n')
    return head + '\n\n'.join(parts) + '\n</div>\n</section>'


# =============================================================================
# Worked examples
# =============================================================================

def worked_examples() -> list[dict]:
    """The exam-style examples: number, title, the chapter each belongs to, problem and solution."""
    _, text = strip_front(read('worked_examples', SD.WORKED))
    out = []
    for chunk in re.split(r'(?m)^### +', text)[1:]:
        head, _, rest = chunk.partition('\n')
        m = re.match(r'^Example (\d+):\s*(.*?)(?:\s*\*\((.*?)\)\*)?\s*$', head.strip())
        num, title, src = (m.group(1), m.group(2), m.group(3)) if m else ('', head.strip(), None)
        rest = re.sub(r'(?m)^-{3,}\s*$', '', rest).strip('\n')
        parts = re.split(r'(?m)^\*\*Solution:?\*\*:?[ \t]*', rest, maxsplit=1)
        cm = re.search(r'Chapter (\d+)', src or '')
        ex = {'num': num, 'title': title, 'src': src, 'chapter': int(cm.group(1)) if cm else None, 'problem': None, 'solution': None, 'body': rest}
        if len(parts) == 2:
            ex['problem'] = re.sub(r'^\s*\*\*Problem:?\*\*:?[ \t]*', '', parts[0].strip('\n'))
            ex['solution'] = parts[1]
        out.append(ex)
    if not out:
        warn(f'{SD.WORKED}: no examples found')
    return out


def example_block(ex: dict, anchor: str, chip: str = '', heading: bool = True) -> str:
    block = [f'<div class="prob" id="{anchor}">',
             f'  <div class="prob-head"><span class="pn">Example {ex["num"]}</span>{chip}</div>']
    if heading:
        block.append(f'  <h3>{md_inline(ex["title"])}</h3>')
    if ex['solution'] is not None:
        block.append(f'  <div class="prob-body">{fragment(ex["problem"], figures=False)}</div>')
        block.append(f'  <details><summary>Show solution</summary>\n    <div class="sol">{fragment(ex["solution"], figures=False)}</div>\n  </details>')
    else:
        block.append(f'  <div class="prob-body">{fragment(ex["body"], figures=False)}</div>')
    block.append('</div>')
    return '\n'.join(block)


# =============================================================================
# Python labs
# =============================================================================

def nb_markdown(text: str) -> str:
    """A notebook's Markdown cell uses $...$; rewrite it into the form the rest of the pipeline reads."""
    return github_math.normalize(text, warn=lambda m: None)


def code_block(label: str, source: str, output: str = '') -> str:
    out = f'<div class="out"><span class="lbl">Output</span>{esc(output, quote=False)}</div>' if output else ''
    return (f'<div class="code">\n  <div class="code-bar"><span class="fname">{label}</span>'
            f'<button class="copy" type="button">Copy</button></div>\n<pre><code>{esc(source, quote=False)}</code></pre>{out}\n</div>')


def lab_section(lab: str, anchor: str) -> tuple[str, str]:
    """One lab as a page section.  Returns (title, html)."""
    sol, stu = f'labs/{lab}_solution.ipynb', f'labs/{lab}_student.ipynb'
    nb = json.loads(read(sol))
    num = re.match(r'lab(\d+)_', lab).group(1)
    key = f'lab{num}'
    rec_path = os.path.join(ROOT, 'assets', 'labs', key + '.json')
    record = json.load(open(rec_path, encoding='utf-8'))['cells'] if os.path.exists(rec_path) else []
    if not record:
        warn(f'{key}: no recorded output (run tools/run_labs.py)')

    title, intro_md, panels, pending, ncode = f'Lab {num}', '', [], [], 0
    for cell in nb['cells']:
        src = ''.join(cell['source']) if isinstance(cell['source'], list) else cell['source']
        if cell['cell_type'] == 'markdown':
            lines = src.split('\n')
            if lines and lines[0].startswith('# '):
                m = re.search(r'Lab \d+:\s*(.*)$', lines[0])
                title = m.group(1).strip() if m else lines[0][2:].strip()
                intro_md = '\n'.join(ln for ln in lines[1:] if not META_RE.match(ln))
                continue
            m = re.match(r'^#{2,3}\s+(.*)$', lines[0]) if lines else None
            panels.append({'title': m.group(1).strip() if m else 'Notes', 'task': '\n'.join(lines[1:] if m else lines), 'code': []})
        elif cell['cell_type'] == 'code':
            ncode += 1
            out = record[ncode - 1] if ncode <= len(record) else {'text': '', 'images': [], 'stills': [], 'plotly': [], 'widget': False}
            item = (ncode, src, out)
            if panels:
                panels[-1]['code'].append(item)
            else:
                pending.append(item)

    def render_code(src: str, out: dict, label: str) -> str:
        bits = [code_block(label, src.rstrip('\n'), out.get('text', ''))]
        for img in out.get('images', []):
            bits.append(f'<img class="plot" src="assets/labs/{img}" alt="Plot produced by the code above" loading="lazy">')
        for k, still in enumerate(out.get('stills', [])):
            name = out['plotly'][k] if k < len(out.get('plotly', [])) else ''
            bits.append(f'<figure class="fig3d" data-fig3d="{name}"><img class="plot" src="assets/labs/{still}" '
                        f'alt="Still picture of the interactive 3-D figure produced by the code above" loading="lazy">'
                        f'<p class="plotcap">A still of the 3-D figure. In the notebook it can be turned with the mouse.</p></figure>')
        if out.get('plotly') and not out.get('stills'):
            bits.append('<p class="pynote">This cell draws an interactive 3-D figure; run the notebook to see and turn it.</p>')
        if out.get('widget'):
            bits.append('<p class="pynote">In the notebook this cell also shows sliders that redraw the picture as you move them.</p>')
        return '\n'.join(bits)

    body = [f'<section class="section" id="{anchor}">', '<div class="measure">',
            '<div class="sec-no">Python lab · optional</div>',
            f'<h2>Lab {num}: {md_inline(nb_markdown(title))}</h2>',
            '<p class="labintro">Nothing else in the course depends on this lab. Each panel below is one exercise of the lab, '
            'with a worked solution and the output that code produced when it was run. To try the lab yourself first, '
            'open the student notebook, which has the same exercises with the code left for you to write.</p>',
            '<div class="nblinks">'
            f'<a href="{COLAB}/{stu}">Student notebook in Colab</a>'
            f'<a href="{GH}/blob/{SD.BRANCH}/{stu}">Student notebook on GitHub</a>'
            f'<a href="{GH}/blob/{SD.BRANCH}/{sol}">Solution notebook</a></div>']
    if intro_md.strip():
        intro = fragment(nb_markdown(intro_md), figures=False)
        for h in intro.find_all(['h1', 'h2', 'h3']):
            h.name = 'h4'
        body.append(str(intro))
    short = f'lab{num}'
    for k, panel in enumerate(panels):
        inner = []
        if panel['task'].strip():
            inner.append(str(fragment(nb_markdown(panel['task']), figures=False)))
        if k == 0:
            for _, src, out in pending:
                inner.append(render_code(src, out, f'<b>{short}</b> — setup: run this first'))
        tag = esc(text_of(md_inline(nb_markdown(panel['title']))).split(':')[0].lower())
        for _, src, out in panel['code']:
            inner.append(render_code(src, out, f'<b>{short}</b> — {tag}'))
        body.append('<details class="pylab">\n<summary><span class="badge">Optional · Python</span>'
                    f'<span class="t">{md_inline(nb_markdown(panel["title"]))}</span></summary>\n<div class="pybody">\n'
                    + '\n'.join(inner) + '\n</div>\n</details>')
    body += ['</div>', '</section>']
    return title, '\n'.join(body)


# =============================================================================
# Pages
# =============================================================================

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&amp;'
         'family=Newsreader:ital,opsz,wght@0,6..72,400..700;1,6..72,400..700&amp;family=IBM+Plex+Mono:wght@400;500;600&amp;display=swap" rel="stylesheet">')

ARROW = ('<span class="arrowmark" aria-hidden="true"><svg width="64" height="40" viewBox="0 0 64 40">'
         '<path d="M4 20 L52 20" fill="none" stroke="var(--arrow)" stroke-width="1.8" stroke-linecap="round"/>'
         '<path d="M44 12 L52 20 L44 28" fill="none" stroke="var(--arrow)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
         '</svg></span>')


def jpeg_size(path: str) -> tuple[int, int]:
    """Width and height of a JPEG file, read from its frame header."""
    with open(path, 'rb') as fh:
        data = fh.read()
    if data[:2] != b'\xff\xd8':
        raise ValueError(f'not a JPEG file: {path}')
    i = 2
    while i + 9 <= len(data):
        if data[i] != 0xFF:
            raise ValueError(f'damaged JPEG file: {path}')
        marker = data[i + 1]
        if marker == 0xFF:                                   # a fill byte before a marker
            i += 1
        elif marker in (0xC0, 0xC1, 0xC2):                   # start of frame: baseline, extended, progressive
            return int.from_bytes(data[i + 7:i + 9], 'big'), int.from_bytes(data[i + 5:i + 7], 'big')
        elif marker == 0x01 or 0xD0 <= marker <= 0xD9:       # markers that stand alone
            i += 2
        else:                                                # every other segment says how long it is
            i += 2 + int.from_bytes(data[i + 2:i + 4], 'big')
    raise ValueError(f'no frame header in JPEG file: {path}')


def social_tags(title: str, description: str, file: str = '') -> str:
    """The tags that a link preview reads when the page is shared: title, description and the picture.

    A preview is made by a robot that fetches the page from outside, so every address has to be complete.
    """
    card = os.path.join(ROOT, SD.SOCIAL_CARD)
    if not os.path.exists(card):
        warn(f'{file or "index.html"}: the picture for link previews is missing: {SD.SOCIAL_CARD}')
        return ''
    width, height = jpeg_size(card)
    image = SD.SITE + SD.SOCIAL_CARD
    tags = [
        '<!-- What a link preview shows when this page is shared -->',
        '<meta property="og:type" content="website">',
        f'<meta property="og:url" content="{esc(SD.SITE + file)}">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(description)}">',
        f'<meta property="og:image" content="{esc(image)}">',
        '<meta property="og:image:type" content="image/jpeg">',
        f'<meta property="og:image:width" content="{width}">',
        f'<meta property="og:image:height" content="{height}">',
        f'<meta property="og:image:alt" content="{esc(SD.SOCIAL_CARD_ALT)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{esc(title)}">',
        f'<meta name="twitter:description" content="{esc(description)}">',
        f'<meta name="twitter:image" content="{esc(image)}">',
        f'<meta name="twitter:image:alt" content="{esc(SD.SOCIAL_CARD_ALT)}">',
    ]
    return '\n' + '\n'.join(tags)


def page(title: str, description: str, body: str, comment: str, home: bool = False, scripts: bool = True,
         social: str = '') -> str:
    tail = ('<script src="assets/katex/katex.min.js"></script>\n<script src="assets/config.js"></script>\n'
            '<script src="assets/graphs.js"></script>\n<script src="assets/course.js"></script>\n') if scripts else ''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<!-- {comment} -->
<!-- Generated by tools/build_site.py. Edit the sources (see that file), not this page. -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="author" content="{esc(SD.AUTHOR)}">{social}
{FONTS}
<link rel="stylesheet" href="assets/katex/katex.min.css">
<link rel="stylesheet" href="assets/course.css">
<script>document.documentElement.className += " js";</script>
</head>
<body{' class="home"' if home else ''}>

<div class="wrap">
{glue(ampersands(body))}
</div>
{tail}</body>
</html>
'''


GLUE_RE = re.compile(r'([(\[“‘]*)<span class="tex">([^<]+)</span>([.,;:!?)\]’”]*)')


def glue(markup: str) -> str:
    """Keep formulas and the punctuation around them together, so that a line never begins
    with the full stop that ends a formula.  A short formula is not broken at all and holds
    on to the brackets and stops that touch it; a longer one may still be broken at its
    relation signs, and a stop that follows it is set as the last thing in the formula."""
    def fix(m):
        lead, tex, trail = m.group(1), m.group(2), m.group(3)
        if github_math.est_width(html.unescape(tex)) <= 16:
            return f'<span class="nb">{m.group(0)}</span>'
        stop = re.match(r'[.,;:]+', trail)
        if stop and not tex.rstrip().endswith(('.', ',', ';', ':')):
            return f'{lead}<span class="tex">{tex}{stop.group(0)}</span>{trail[stop.end():]}'
        return m.group(0)
    return GLUE_RE.sub(fix, markup)


AMP_RE = re.compile(r'(<h([1-4])\b[^>]*>)(.*?)(</h\2>)', re.S)


def ampersands(markup: str) -> str:
    """In headings, set "&" in the italic of the text face (the display face draws an eccentric one)."""
    def fix(m):
        parts = re.split(r'(<span class="tex">.*?</span>)', m.group(3), flags=re.S)
        inner = ''.join(p if p.startswith('<span class="tex">') else p.replace('&amp;', '<span class="amp">&amp;</span>') for p in parts)
        return m.group(1) + inner + m.group(4)
    return AMP_RE.sub(fix, markup)


def accent(title: str, part: str) -> str:
    t = esc(title, quote=False)
    p = esc(part, quote=False)
    return t.replace(p, f'<span class="q">{p}</span>', 1) if p and p in t else t


PLAIN = {'\\times': '×', '\\cdot': '·', '\\perp': '⊥', '\\Sigma': 'Σ', '\\lambda': 'λ', '\\sigma': 'σ', '^T': 'ᵀ'}


def plain_title(md: str) -> str:
    """A title or sentence as plain text: "... & $`A = LU`$" becomes "... & A = LU"."""
    def plain(m):
        tex = m.group(1)
        for cmd, char in PLAIN.items():
            tex = tex.replace(cmd, char)
        return re.sub(r'\\[a-zA-Z]+\s*|[{}]', '', tex).strip()
    return re.sub(r'\$`(.*?)`\$', plain, md)


def title_html(md: str, part: str = '') -> str:
    """A title for a heading: formulas typeset, and the words `part` in the accent colour."""
    t = md_inline(md)
    p = esc(part, quote=False)
    return t.replace(p, f'<span class="q">{p}</span>', 1) if p and p in t else t


def chapter_file(ch: dict) -> str:
    return f'ch{ch["no"]:02d}-{ch["slug"]}.html'


WORKED_FILE = 'worked-examples.html'
WORKED_TITLE = 'Worked Exam Examples'


def sequence() -> list[dict]:
    """Every page after the index, in reading order."""
    seq = []
    for ch in SD.CHAPTERS:
        seq.append({'kind': 'chapter', 'ch': ch, 'file': chapter_file(ch), 'label': f'Chapter {ch["no"]}',
                    'title': chapter_title(ch), 'blurb': ch['lede']})
    seq.append({'kind': 'worked', 'file': WORKED_FILE, 'label': 'Worked examples', 'title': WORKED_TITLE, 'blurb': SD.WORKED_BLURB})
    return seq


def pager(seq: list[dict], i: int) -> str:
    nxt = seq[i + 1] if i + 1 < len(seq) else None
    prev = seq[i - 1] if i > 0 else None
    out = []
    if nxt:
        out.append(f'<div class="next">\n  {ARROW}\n  <div>\n    <span class="ntag">Coming next · {esc(nxt["label"])}</span>\n'
                   f'    <h3><a href="{nxt["file"]}">{md_inline(nxt["title"])}</a></h3>\n    <p>{md_inline(nxt["blurb"])}</p>\n  </div>\n</div>')
    left = f'<a href="{prev["file"]}">← {esc(prev["label"])}</a>' if prev else '<a href="index.html">← All chapters</a>'
    mid = '<a href="index.html">All chapters</a>' if prev else ''
    right = f'<a href="{nxt["file"]}">{esc(nxt["label"])} →</a>' if nxt else '<a href="index.html">All chapters →</a>'
    out.append(f'<nav class="pager" aria-label="Chapter navigation">{left}{mid}{right}</nav>')
    return '\n'.join(out)


def footer(where: str) -> str:
    return (f'<footer>Open-Source Linear Algebra · {esc(where)}<br>{esc(SD.AUTHOR)} · text CC BY 4.0 · code MIT · '
            f'<a href="{GH}" style="color:inherit">source on GitHub</a></footer>')


GALLERY: list[dict] = []          # every figure met while building the chapters, in reading order
LAB_HOME = {int(re.match(r'lab(\d+)_', lab).group(1)): ch for ch in SD.CHAPTERS for lab in ch['labs']}


def link_labs(markup: str, here: dict) -> str:
    """A mention of "Lab 3" in the notes becomes a link to that lab."""
    def fix(m):
        home = LAB_HOME.get(int(m.group(1)))
        if home is None:
            return m.group(0)
        k = [int(re.match(r'lab(\d+)_', lab).group(1)) for lab in home['labs']].index(int(m.group(1)))
        anchor = f'lab{k + 1}' if len(home['labs']) > 1 else 'lab'
        return f'<a href="{"" if home is here else chapter_file(home)}#{anchor}">{m.group(0)}</a>'
    return re.sub(r'<strong>Lab (\d+)</strong>', fix, markup)


def chapter_page(seq: list[dict], i: int, examples: list[dict]) -> str:
    entry = seq[i]
    ch = entry['ch']
    title = entry['title']
    sections = lecture_sections(ch)
    for s in sections:
        s['body'] = link_labs(s['body'], ch)
        for name, caption in s['figs']:
            GALLERY.append({'name': name, 'caption': caption, 'ch': ch, 'href': f'{entry["file"]}#{s["id"]}', 'where': f'Chapter {ch["no"]} · §{s["sec"]}'})
    if not sections:
        warn(f'{entry["file"]}: no lecture sections found')
    mine = [ex for ex in examples if ex['chapter'] == ch['no']]
    labs = [lab_section(lab, f'lab{k + 1}' if len(ch['labs']) > 1 else 'lab') for k, lab in enumerate(ch['labs'])]
    ex_html = exercises(ch, {sec['id'] for sec in sections})
    nch = len(SD.CHAPTERS)

    toc = [f'<li><a href="#{s["id"]}"><span class="n">§{s["sec"]}</span><span>{s["title"]}</span></a></li>' for s in sections]
    if mine:
        what = md_inline(mine[0]['title']) if len(mine) == 1 else 'Worked examples'
        toc.append(f'<li><a href="#example"><span class="n">Exam</span><span>Worked example: {what}</span></a></li>' if len(mine) == 1 else
                   f'<li><a href="#example"><span class="n">Exam</span><span>{what}</span></a></li>')
    for k, (lab_title, _) in enumerate(labs):
        anchor = f'lab{k + 1}' if len(labs) > 1 else 'lab'
        toc.append(f'<li><a href="#{anchor}"><span class="n">Lab</span><span>{md_inline(nb_markdown(lab_title))} <span class="opt">optional</span></span></a></li>')
    if ex_html:
        toc.append('<li><a href="#exercises"><span class="n">Ex.</span><span>Exercises, with solutions</span></a></li>')

    body = [f'''<nav class="topnav measure" aria-label="Course">
  <a href="index.html">← All chapters</a>
  <button class="pytoggle" type="button" aria-pressed="false">Python lab: closed</button>
</nav>

<header class="hero measure">
  <div class="crumbs"><a href="index.html">Open-Source Linear Algebra</a> · <b>Chapter {ch["no"]} of {nch}</b></div>
  <div class="eyebrow">{esc(SD.COURSE)} <span class="dot">·</span> Chapter {ch["no"]:02d}</div>
  <h1>{title_html(title, ch["accent"])}</h1>
  <p class="lede">{md_inline(ch["lede"])}</p>
  <figure class="hero-diagram"><div class="board plot wide">{inline_svg(ch["hero"], "-hero", True)}</div></figure>
  <nav class="toc one" aria-label="In this chapter">
    <span class="tag">In this chapter</span>
    <ul>
      {(chr(10) + "      ").join(toc)}
    </ul>
  </nav>
  <p class="dl">This page is built from plain files in the repository: <a href="{GH}/blob/{SD.BRANCH}/lectures/{ch["file"]}">notes</a> · <a href="{GH}/blob/{SD.BRANCH}/exercises/ch{ch["no"]:02d}_exercises.md">exercises</a> · <a href="{GH}/blob/{SD.BRANCH}/exercises/ch{ch["no"]:02d}_solutions.md">solutions</a> · <a href="{GH}/tree/{SD.BRANCH}/labs">labs</a></p>
</header>

<main>''']
    for s in sections:
        body.append(f'<section class="section" id="{s["id"]}">\n<div class="measure">\n<div class="sec-no">§ {s["sec"]}</div>\n'
                    f'<h2>{s["title"]}</h2>\n{s["body"]}\n</div>\n</section>')
    if mine:
        one = len(mine) == 1
        chip = lambda ex: f'<a class="tier" href="{WORKED_FILE}#example{ex["num"]}">all the worked examples →</a>'
        blocks = '\n\n'.join(example_block(ex, f'example-{ex["num"]}', chip(ex), heading=not one) for ex in mine)
        body.append('<section class="section" id="example">\n<div class="measure">\n<div class="sec-no">Worked example</div>\n'
                    f'<h2>{md_inline(mine[0]["title"]) if one else "Worked examples"}</h2>\n'
                    f'<p>{"An exam-style problem" if one else "Exam-style problems"} on this chapter, worked step by step. '
                    f'Try {"it" if one else "each one"} before opening the solution.</p>\n{blocks}\n</div>\n</section>')
    body += [html_ for _, html_ in labs]
    if ex_html:
        body.append(ex_html)
    body.append(f'<section class="section">\n<div class="measure">\n{pager(seq, i)}\n</div>\n</section>')
    body.append('</main>\n\n' + footer(f'Chapter {ch["no"]}'))
    markup = place_figures('\n\n'.join(body))
    return page(f'{plain_title(title)} — {SD.COURSE}, Chapter {ch["no"]}', plain_title(ch['lede']), markup,
                f'Open-Source Linear Algebra — Chapter {ch["no"]}: {plain_title(title)}')


def worked_page(seq: list[dict], i: int, examples: list[dict]) -> str:
    by_no = {ch['no']: ch for ch in SD.CHAPTERS}
    probs, toc = [], []
    for ex in examples:
        home = by_no.get(ex['chapter'])
        chip = (f'<a class="tier" href="{chapter_file(home)}">Chapter {home["no"]}</a>' if home
                else (f'<span class="tier">{esc(ex["src"])}</span>' if ex['src'] else ''))
        probs.append(example_block(ex, f'example{ex["num"]}', chip))
        toc.append(f'<li><a href="#example{ex["num"]}"><span class="n">{ex["num"]}</span><span>{md_inline(ex["title"])}</span></a></li>')
    count = {6: 'Six'}.get(len(probs), str(len(probs)))
    body = f'''<nav class="topnav measure" aria-label="Course">
  <a href="index.html">← All chapters</a>
</nav>

<header class="hero measure">
  <div class="crumbs"><a href="index.html">Open-Source Linear Algebra</a> · <b>Worked examples</b></div>
  <div class="eyebrow">{esc(SD.COURSE)} <span class="dot">·</span> Exam review</div>
  <h1>Worked <span class="q">Exam Examples</span></h1>
  <p class="lede">{md_inline(SD.WORKED_BLURB)}</p>
  <nav class="toc one" aria-label="On this page">
    <span class="tag">On this page</span>
    <ul>
      {(chr(10) + "      ").join(toc)}
    </ul>
  </nav>
  <p class="dl">Also kept as plain Markdown: <a href="{GH}/blob/{SD.BRANCH}/worked_examples/{SD.WORKED}">{esc(SD.WORKED)}</a></p>
</header>

<main>
<section class="section" id="examples">
<div class="measure">
<div class="sec-no">Worked examples</div>
<h2>{count} problems, worked in full</h2>
<p>Try each problem before opening its solution. Each example also appears on the page of the chapter it belongs to.</p>
<div class="solbar"><button type="button" aria-pressed="false">Show every solution</button></div>
{(chr(10) * 2).join(probs)}
</div>
</section>
<section class="section">
<div class="measure">
{pager(seq, i)}
</div>
</section>
</main>

{footer("worked examples")}'''
    return page(f'{WORKED_TITLE} — Open-Source {SD.COURSE}', plain_title(SD.WORKED_BLURB), body,
                'Open-Source Linear Algebra — worked exam examples')


def figures_page() -> str:
    """Every figure on one page, each with a link to the section it belongs to."""
    seen, parts = {}, []
    for item in GALLERY:
        if item['name'] in seen:
            seen[item['name']]['also'].append(item)
        else:
            item['also'] = []
            seen[item['name']] = item
    for ch in SD.CHAPTERS:
        figs = [it for it in seen.values() if it['ch'] is ch]
        if not figs:
            continue
        block = [f'<section class="section" id="ch{ch["no"]}">\n<div class="measure">\n<div class="sec-no">Chapter {ch["no"]}</div>\n'
                 f'<h2>{md_inline(chapter_title(ch))}</h2>']
        for it in figs:
            links = ' · '.join(f'<a href="{x["href"]}">{esc(x["where"])}</a>' for x in [it] + it['also'])
            block.append(f'<figure data-live="{it["name"]}" id="{it["name"]}"><div class="board plot wide" data-fig="{it["name"]}"></div>'
                         f'<figcaption>{it["caption"]} <span class="where">{links}</span></figcaption></figure>')
        block.append('</div>\n</section>')
        parts.append('\n'.join(block))
    jump = ''.join(f'<a href="#ch{c["no"]}">Chapter {c["no"]}</a>' for c in SD.CHAPTERS if any(it['ch'] is c for it in seen.values()))
    body = f'''<nav class="topnav measure" aria-label="Course">
  <a href="index.html">← All chapters</a>
</nav>

<header class="hero measure">
  <div class="crumbs"><a href="index.html">Open-Source Linear Algebra</a> · <b>Figures</b></div>
  <div class="eyebrow">{esc(SD.COURSE)} <span class="dot">·</span> {len(seen)} figures</div>
  <h1>The <span class="q">Figures</span></h1>
  <p class="lede">Every figure in the course on one page. Each caption ends with the section the figure belongs to.</p>
  <nav class="jump" aria-label="Chapters">{jump}</nav>
</header>

<main>
<div id="livecheck" hidden></div>
{(chr(10) * 2).join(parts)}
</main>

{footer("figures")}'''
    return page(f'The Figures — Open-Source {SD.COURSE}', f'Every figure of the Open-Source {SD.COURSE} course on one page.',
                place_figures(body), 'Open-Source Linear Algebra — all figures')


def _arrow(p: tuple[float, float], q: tuple[float, float], colour: str, width: float = 2.0, dash: str = '') -> str:
    """An arrow from p to q, as SVG."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / n, dy / n
    a, b = 9.0, 3.6                 # head length and half-width
    base = (q[0] - a * ux, q[1] - a * uy)
    l = (base[0] - b * uy, base[1] + b * ux)
    r = (base[0] + b * uy, base[1] - b * ux)
    f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
    line = (f'<path d="M{f(p[0])} {f(p[1])} L{f(base[0])} {f(base[1])}" fill="none" stroke="{colour}" stroke-width="{width}" '
            f'stroke-linecap="round"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>')
    head = f'<path d="M{f(q[0])} {f(q[1])} L{f(l[0])} {f(l[1])} L{f(r[0])} {f(r[1])} Z" fill="{colour}"/>'
    return line + head


def hero_mark() -> str:
    """The picture on the index page: b as a combination of two columns."""
    o, u, v = (46.0, 146.0), (168.0, -30.0), (62.0, -86.0)
    a1, a2 = (o[0] + u[0], o[1] + u[1]), (o[0] + v[0], o[1] + v[1])
    b = (a1[0] + v[0], a1[1] + v[1])
    pts = ' '.join(f'{x:.0f},{y:.0f}' for x, y in (o, a1, b, a2))
    face = 'font-family="Newsreader, Georgia, serif" font-size="17"'
    bold = lambda s: f'<tspan font-style="normal" font-weight="700">{s}</tspan>'
    return f'''<div class="hero-mark" aria-hidden="true">
    <svg viewBox="0 0 360 170">
      <path d="M18 146 H342 M46 164 V12" fill="none" stroke="#5A5D66" stroke-width="1.1"/>
      <polygon points="{pts}" fill="#2A3FA6" fill-opacity=".10"/>
      <path d="M{a2[0]:.0f} {a2[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" fill="none" stroke="#2A3FA6" stroke-width="1.2" stroke-dasharray="5 5"/>
      {_arrow(a1, b, "#8F5212", 2.0, "6 5")}
      {_arrow(o, a1, "#2A3FA6", 2.2)}
      {_arrow(o, a2, "#8F5212", 2.2)}
      {_arrow(o, b, "#121318", 1.6)}
      <text x="{o[0] + 0.56 * u[0]:.0f}" y="{o[1] + 0.56 * u[1] - 9:.0f}" {face} font-style="italic" fill="#2A3FA6">x₁{bold("a")}₁</text>
      <text x="{a2[0] - 46:.0f}" y="{a2[1] + 4:.0f}" {face} font-style="italic" fill="#8F5212">x₂{bold("a")}₂</text>
      <text x="{b[0] + 12:.0f}" y="{b[1] + 6:.0f}" {face} font-style="italic" fill="#121318">{bold("b")} = A{bold("x")}</text>
    </svg>
  </div>'''


def index_page(seq: list[dict], examples: list[dict]) -> str:
    cards = []
    for ch in SD.CHAPTERS:
        chips = ''.join(f'<span>{esc(t, quote=False)}</span>' for t in ch['topics'])
        if ch['labs']:
            chips += '<span class="py">python lab</span>'
        cards.append(f'''<a class="card" href="{chapter_file(ch)}">
        <span class="no">Chapter {ch["no"]:02d}</span>
        <span class="go">read →</span>
        <h2>{md_inline(chapter_title(ch))}</h2>
        <p class="blurb">{md_inline(ch["lede"])}</p>
        <div class="topics">{chips}</div>
      </a>''')
    cards.append(f'''<a class="card review" href="{WORKED_FILE}">
        <span class="no">Exam review</span>
        <span class="go">read →</span>
        <h2>{WORKED_TITLE}</h2>
        <p class="blurb">{md_inline(SD.WORKED_BLURB)}</p>
      </a>''')
    words = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten'}
    nchap, nlab = len(SD.CHAPTERS), sum(len(ch['labs']) for ch in SD.CHAPTERS)
    wchap, wlab = words.get(nchap, str(nchap)), words.get(nlab, str(nlab))
    with_lab = sum(1 for ch in SD.CHAPTERS if ch['labs'])
    body = f'''<header class="hero measure">
  <div class="eyebrow">{wchap.capitalize()} chapters <span class="dot">·</span> {wlab} Python labs · open source</div>
  <h1>Open-Source <span class="q">Linear Algebra</span></h1>
  <p class="lede">From the column picture and <span class="tex">A = LU</span> to the singular value decomposition, in the order of Gilbert Strang’s course: full lectures with worked examples and figures that draw themselves, an exam-style problem worked in full for every chapter, exercises with solutions, and optional Python labs.</p>
  {hero_mark()}
</header>

<main>
<section class="section">
  <div class="measure">
    <div class="sec-no">The course</div>
    <p class="intro">This is the open-source linear algebra course ({esc(SD.CODE)}) of {esc(SD.AUTHOR)}, professor emeritus at Bakersfield College, modeled on the sequence of Gilbert Strang’s <em>Introduction to Linear Algebra</em>. Each chapter is one page. The lectures explain each idea in full, with worked examples and figures, and with the main definitions and theorems set off in boxes. After them come an exam-style problem worked step by step, and exercises whose solutions stay hidden until you ask for them. <strong>No programming is required.</strong> For readers who know some Python, {words.get(with_lab, str(with_lab))} of the {wchap} chapters also carry an optional lab in which the chapter’s ideas are computed and plotted, and every output shown was produced by the code shown.</p>

    <nav class="cards" aria-label="Chapters">
      {(chr(10) + "      ").join(cards)}
    </nav>

    <div class="how">
      <span class="tag">How to use these pages</span>
      <p><strong>With pencil and paper.</strong> Every chapter can be read from start to finish without a computer. Work each example and exercise before opening its solution.</p>
      <p><strong>With Python, if you like.</strong> The labs are folded away near the end of a chapter; the button at the top of a chapter page opens or closes them. All {wlab} labs are Jupyter notebooks in the repository, each in a student version and a solution version, and each can be opened in Colab from its chapter page.</p>
      <p><strong>The pictures.</strong> All the figures are gathered on <a href="figures.html">one page</a>, each with a link to the section it comes from.</p>
      <p><strong>As plain files.</strong> The lectures, exercises and solutions are also kept as Markdown, readable directly on <a href="{GH}">GitHub</a>. Text is licensed CC BY 4.0 and code MIT, so the material may be reused and adapted with credit.</p>
    </div>
  </div>
</section>
</main>

<footer>Open-Source Linear Algebra · index<br>{esc(SD.AUTHOR)} · text CC BY 4.0 · code MIT · <a href="{GH}" style="color:inherit">source on GitHub</a></footer>'''
    title = f'Open-Source {SD.COURSE}'
    description = ('Linear algebra as an open course in the Strang sequence: lectures with worked examples and figures, '
                   'worked exam problems, exercises with solutions, and optional Python labs.')
    return page(title, description, body, 'Open-Source Linear Algebra — course index', home=True,
                social=social_tags(title, description))


# =============================================================================
# Checks
# =============================================================================

def check_pages(pages: dict[str, str]) -> None:
    for name, markup in pages.items():
        soup = soup_of(re.sub(r'<svg.*?</svg>', '', markup, flags=re.S))
        ids = [t['id'] for t in soup.find_all(id=True)]
        for dup in sorted({i for i in ids if ids.count(i) > 1}):
            warn(f'{name}: id used twice: {dup}')
        for a in soup.find_all('a', href=True):
            href = a['href']
            if href.startswith('#'):
                if href[1:] not in ids:
                    warn(f'{name}: link to a missing anchor {href}')
            elif not re.match(r'^[a-z]+:', href):
                target = href.split('#')[0]
                if target not in pages and not os.path.exists(os.path.join(ROOT, target)):
                    warn(f'{name}: link to a missing page {href}')
        for img in soup.find_all('img', src=True):
            if not os.path.exists(os.path.join(ROOT, img['src'])):
                warn(f'{name}: missing picture {img["src"]}')
        for node in soup.find_all(string=re.compile(r'\$`|`\$|\$\$')):
            if not node.find_parent(['code', 'pre', 'script']) and not node.find_parent(class_='tex'):
                warn(f'{name}: mathematics left unconverted near: {str(node)[:70]!r}')
        for board in soup.find_all(class_='board'):
            if 'plot' in board.get('class', []) and board.get('data-fig') and not re.search(
                    r'data-fig="' + re.escape(board['data-fig']) + r'"><svg', markup):
                warn(f'{name}: figure {board["data-fig"]} was not drawn in')
        empty = [t for t in soup.find_all(class_='tex') if not t.get_text().strip()]
        if empty:
            warn(f'{name}: {len(empty)} empty formulas')
        check_social(name, soup)


def check_social(name: str, soup: BeautifulSoup) -> None:
    """A page that names a picture for link previews must name one that exists, with its true size."""
    tag = soup.find('meta', attrs={'property': 'og:image'})
    if tag is None:
        if name == 'index.html':
            warn(f'{name}: no picture for link previews (og:image)')
        return
    meta = {m.get('property') or m.get('name'): m.get('content', '') for m in soup.find_all('meta')}
    image = meta['og:image']
    if not image.startswith(SD.SITE):
        warn(f'{name}: the link-preview picture needs a complete address under {SD.SITE}, not {image}')
        return
    local = os.path.join(ROOT, image[len(SD.SITE):])
    if not os.path.exists(local):
        warn(f'{name}: the link-preview picture is missing: {image[len(SD.SITE):]}')
        return
    width, height = jpeg_size(local)
    if (meta.get('og:image:width'), meta.get('og:image:height')) != (str(width), str(height)):
        warn(f'{name}: the link-preview picture is {width} x {height}, but the page says otherwise')
    if width < 1200 or not 1.85 <= width / height <= 1.95:
        warn(f'{name}: the link-preview picture should be at least 1200 wide and about 1.91 times as wide as high '
             f'(1200 x 630); it is {width} x {height}')
    if os.path.getsize(local) > 600 * 1024:
        warn(f'{name}: the link-preview picture is over 600 KB, which some services refuse')
    for key in ('og:url', 'og:title', 'og:description', 'twitter:card', 'twitter:image'):
        if not meta.get(key):
            warn(f'{name}: link-preview tag missing: {key}')
    if meta.get('twitter:image') != image:
        warn(f'{name}: og:image and twitter:image disagree')
    if not meta.get('og:url', '').startswith(SD.SITE):
        warn(f'{name}: og:url should be a complete address under {SD.SITE}')


def main(argv: list[str]) -> int:
    check_only = '--check' in argv
    seq = sequence()
    examples = worked_examples()
    pages = {'index.html': index_page(seq, examples)}
    for i, entry in enumerate(seq):
        pages[entry['file']] = chapter_page(seq, i, examples) if entry['kind'] == 'chapter' else worked_page(seq, i, examples)
    pages['figures.html'] = figures_page()
    for ex in examples:
        if ex['chapter'] not in {ch['no'] for ch in SD.CHAPTERS}:
            warn(f'worked example {ex["num"]} is not marked with a chapter of the course')
    check_pages(pages)
    stats = []
    for name, markup in pages.items():
        if not check_only:
            with open(os.path.join(ROOT, name), 'w', encoding='utf-8') as fh:
                fh.write(markup)
        stats.append((name, markup.count('class="tex'), markup.count('<figure'), markup.count('class="prob"'), len(markup) // 1024))
    print(f'{"page":52s} formulas figures problems   KB')
    for row in stats:
        print(f'{row[0]:52s} {row[1]:8d} {row[2]:7d} {row[3]:8d} {row[4]:4d}')
    print(f'{len(pages)} pages {"checked" if check_only else "written"}; '
          f'{sum(r[1] for r in stats)} formulas, {sum(r[3] for r in stats)} problems')
    for msg in PROBLEMS:
        print('  !', msg)
    print(f'{len(PROBLEMS)} problems found')
    return 1 if PROBLEMS else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
