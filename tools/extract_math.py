#!/usr/bin/env python3
"""List every formula in the course's Markdown files as JSON lines:
{"file": ..., "line": ..., "display": bool, "tex": ...}.  Used by check_math.js."""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def formulas(text):
    lines = text.split('\n')
    i = 0
    while i < len(lines):
        s = re.sub(r'^(?:[ \t]*>[ \t]?)*[ \t]*', '', lines[i])
        m = re.match(r'^(`{3,}|~{3,})(.*)$', s)
        if m:
            ticks, info = m.group(1), m.group(2).strip()
            j, block = i + 1, []
            while j < len(lines):
                b = re.sub(r'^(?:[ \t]*>[ \t]?)*[ \t]*', '', lines[j])
                if b.startswith(ticks) and not b[len(ticks):].strip():
                    break
                block.append(b)
                j += 1
            if info == 'math':
                yield i + 1, True, '\n'.join(block)
            i = j + 1
            continue
        for mm in re.finditer(r'\$`([^`]*)`\$', lines[i]):
            yield i + 1, False, mm.group(1)
        i += 1

if __name__ == '__main__':
    files = sys.argv[1:] or [os.path.join(ROOT, f) for f in subprocess.run(
        ['git', 'ls-files', '*.md'], cwd=ROOT, capture_output=True, text=True).stdout.split('\n') if f.strip()]
    for f in files:
        for line, disp, tex in formulas(open(f, encoding='utf-8').read()):
            print(json.dumps({'file': os.path.relpath(f, ROOT), 'line': line, 'display': disp, 'tex': tex}))
