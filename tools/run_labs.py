#!/usr/bin/env python3
"""Run the solution notebooks and keep what they print and plot.

The lab sections of the course pages show each piece of code together with the
output it really produced.  This script produces that record:

    python3 tools/run_labs.py                # run every solution notebook
    python3 tools/run_labs.py lab3           # only the notebooks whose name contains this text

For each notebook it writes  assets/labs/<lab>.json  (the text printed by
every code cell and the names of the pictures it drew) and the pictures themselves.
The notebooks in the repository are not modified.  Afterwards run
tools/build_site.py to rebuild the pages.

Needs nbformat, nbclient, ipykernel and the packages of environment.yml.
Optional: Pillow (smaller picture files) and playwright with Chrome (a still
picture of each interactive 3-D Plotly figure).
"""
from __future__ import annotations

import base64
import glob
import io
import json
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'labs')
ANSI = re.compile(r'\x1b\[[0-9;]*[A-Za-z]')


def lab_key(path: str) -> str:
    """labs/lab2_four_fundamental_subspaces_solution.ipynb -> lab2"""
    return 'lab' + re.search(r'lab(\d+)_', os.path.basename(path)).group(1)


def save_png(data: bytes, dest: str) -> None:
    """Write a PNG, palette-compressed when Pillow is available (plots lose nothing visible)."""
    try:
        from PIL import Image
        im = Image.open(io.BytesIO(data)).convert('RGB')
        im = im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG)
        im.save(dest, format='PNG')
    except Exception:
        with open(dest, 'wb') as fh:
            fh.write(data)


def save_still(data: bytes, base: str) -> str:
    """Write a screenshot of a 3-D figure as a JPEG (smooth colour ramps), or as the PNG it came as."""
    try:
        from PIL import Image
        Image.open(io.BytesIO(data)).convert('RGB').save(base + '.jpg', format='JPEG', quality=88)
        return os.path.basename(base) + '.jpg'
    except Exception:
        with open(base + '.png', 'wb') as fh:
            fh.write(data)
        return os.path.basename(base) + '.png'


def plotly_stills(jobs: list[tuple[str, str]]) -> dict[str, str]:
    """Take a still picture of each Plotly figure (json path -> picture path without extension)."""
    done = {}
    if not jobs:
        return done
    try:
        import plotly
        from playwright.sync_api import sync_playwright
    except Exception:
        return done
    lib = os.path.join(os.path.dirname(plotly.__file__), 'package_data', 'plotly.min.js')
    if not os.path.exists(lib):
        return done
    chrome = next((p for p in ('/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser') if os.path.exists(p)), None)
    with sync_playwright() as pw:
        kw = {'args': ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']}
        if chrome:
            kw['executable_path'] = chrome
        browser = pw.chromium.launch(**kw)
        page = browser.new_page(viewport={'width': 900, 'height': 640}, device_scale_factor=2)
        page.set_content('<html><body style="margin:0;background:#fff"><div id="p" style="width:900px;height:640px"></div></body></html>')
        page.add_script_tag(path=lib)
        for src, dest in jobs:
            fig = json.load(open(src, encoding='utf-8'))
            layout = dict(fig.get('layout', {}))
            layout.update(width=900, height=640)
            try:
                page.evaluate('([d, l]) => Plotly.newPlot("p", d, l, {staticPlot: false, displayModeBar: false})', [fig.get('data', []), layout])
                page.wait_for_timeout(1800)
                shot = page.locator('#p').screenshot(type='png')
                done[src] = save_still(shot, dest)
            except Exception as err:  # a still is a nicety; the page falls back to a note
                print('   (no still for', os.path.basename(src), '-', str(err).split('\n')[0][:80] + ')')
        browser.close()
    return done


def run(path: str) -> dict:
    import nbformat
    from nbclient import NotebookClient

    key = lab_key(path)
    nb = nbformat.read(path, as_version=4)
    t0 = time.time()
    status = 'ok'
    try:
        NotebookClient(nb, timeout=300, kernel_name='python3',
                       resources={'metadata': {'path': os.path.dirname(path)}}).execute()
    except Exception as err:
        status = 'ERROR: ' + str(err).strip().split('\n')[-1][:200]
    record = {'notebook': os.path.relpath(path, ROOT).replace(os.sep, '/'), 'status': status, 'cells': []}
    stills = []
    n = 0
    for cell in nb.cells:
        if cell.cell_type != 'code':
            continue
        n += 1
        text, images, plots, widget = [], [], [], False
        for out in cell.get('outputs', []):
            kind = out.get('output_type')
            if kind == 'stream':
                text.append(out.get('text', ''))
            elif kind == 'error':
                text.append(ANSI.sub('', '\n'.join(out.get('traceback', []))) + '\n')
            elif kind in ('display_data', 'execute_result'):
                data = out.get('data', {})
                if 'image/png' in data:
                    name = f'{key}-cell{n}-{len(images) + 1}.png'
                    save_png(base64.b64decode(data['image/png']), os.path.join(OUT, name))
                    images.append(name)
                elif 'application/vnd.plotly.v1+json' in data:
                    name = f'{key}-cell{n}-{len(plots) + 1}'
                    fig = data['application/vnd.plotly.v1+json']
                    fig = {'data': fig.get('data', []), 'layout': fig.get('layout', {})}
                    with open(os.path.join(OUT, name + '.json'), 'w', encoding='utf-8') as fh:
                        json.dump(fig, fh, separators=(',', ':'))
                    # the same figure as a script, so that a page can load it even when opened from disk
                    with open(os.path.join(OUT, name + '.js'), 'w', encoding='utf-8') as fh:
                        fh.write('(window.COURSE_3D=window.COURSE_3D||{})[' + json.dumps(name) + ']=')
                        json.dump(fig, fh, separators=(',', ':'))
                        fh.write(';\n')
                    plots.append(name)
                    stills.append((os.path.join(OUT, name + '.json'), os.path.join(OUT, name)))
                elif 'application/vnd.jupyter.widget-view+json' in data:
                    widget = True
                elif kind == 'execute_result' and 'text/plain' in data and not data['text/plain'].startswith('<function '):
                    text.append(data['text/plain'] + '\n')
        record['cells'].append({'text': ''.join(text).rstrip('\n'), 'images': images, 'plotly': plots, 'widget': widget})
    made = plotly_stills(stills)
    for src, _ in stills:          # the .js copy is the one the pages use
        os.remove(src)
    for cell in record['cells']:
        cell['stills'] = [made[j] for j in (os.path.join(OUT, p + '.json') for p in cell['plotly']) if j in made]
    with open(os.path.join(OUT, key + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(record, fh, indent=1, ensure_ascii=False)
        fh.write('\n')
    pics = sum(len(c['images']) + len(c['stills']) for c in record['cells'])
    print(f'{key:6s} {status[:60]:60s} {time.time() - t0:5.1f}s  {n} code cells, {pics} pictures')
    return record


def main(argv: list[str]) -> int:
    os.makedirs(OUT, exist_ok=True)
    books = sorted(glob.glob(os.path.join(ROOT, 'labs', '*_solution.ipynb')))
    if argv:
        books = [b for b in books if any(a in os.path.basename(b) for a in argv)]
    bad = 0
    for book in books:
        for old in glob.glob(os.path.join(OUT, lab_key(book) + '-cell*')):
            os.remove(old)
        bad += run(book)['status'] != 'ok'
    print(f'{len(books)} notebooks run, {bad} with errors')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
