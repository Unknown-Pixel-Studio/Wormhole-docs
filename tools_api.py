"""Writes docs/api-reference.md from the XML documentation of the package's public types.

Usage: python tools_api.py <package folder>
"""
import os, re, sys

package = sys.argv[1]
types = []

def clean(xml):
    text = ' '.join(l.strip().lstrip('/').strip() for l in xml.splitlines())
    text = re.sub(r'<(?:see|paramref|seealso) (?:cref|name|langword)="(?:[A-Z]:)?([^"]+)"\s*/>', lambda m: '`' + m.group(1) + '`', text)
    text = re.sub(r'</?(?:para|c)>', '', text)
    for a, b in (('&lt;', '<'), ('&gt;', '>'), ('&amp;', '&')):
        text = text.replace(a, b)
    return re.sub(r'\s+', ' ', text).strip()

def summary_before(lines, i):
    """The <summary> right above line i, past its attributes."""
    j = i - 1
    while j >= 0 and not lines[j].strip().startswith('///'):
        s = lines[j].strip()
        if not s or s.endswith((';', '}', '{')):
            return ''
        j -= 1
    block = []
    while j >= 0 and lines[j].strip().startswith('///'):
        block.insert(0, lines[j]); j -= 1
    m = re.search(r'<summary>(.*?)</summary>', '\n'.join(block), re.S)
    return clean(m.group(1)) if m else ''

TYPE = re.compile(r'^(\s*)public (?:static |sealed |abstract |readonly |partial )*(class|struct|interface|enum) (\w+)')
MEMBER = re.compile(r'^(\s*)public (?!override|delegate)((?:static |readonly |const |event |virtual |sealed )*)([\w<>\[\].,?() ]+?) (\w+)\s*(\(.*|\{.*|=.*|;|$)')

for root, dirs, files in os.walk(os.path.join(package, 'Runtime')):
    if os.sep + 'Burst' in root:
        continue
    for f in sorted(files):
        if not f.endswith('.cs'):
            continue
        lines = open(os.path.join(root, f), encoding='utf-8-sig').read().splitlines()
        ns = next((re.match(r'namespace ([\w.]+)', l).group(1) for l in lines if l.startswith('namespace ')), '')
        stack = []
        for i, line in enumerate(lines):
            m = TYPE.match(line)
            if m:
                indent = len(m.group(1))
                stack = [s for s in stack if s[0] < indent]
                name = '.'.join([s[1]['name'].split('.')[-1] for s in stack if s[0] >= 4] + [m.group(3)])
                t = dict(name=name, kind=m.group(2), ns=ns, doc=summary_before(lines, i), members=[])
                types.append(t); stack.append((indent, t)); continue
            if not stack:
                continue
            indent = len(line) - len(line.lstrip())
            inside = [s for s in stack if s[0] == indent - 4]
            if not inside:
                continue
            t = inside[-1][1]
            if t['kind'] == 'enum':
                v = re.match(r'^\s+(\w+)(?:\s*=\s*[^,]+)?,?\s*(?://.*)?$', line)
                if v: t['members'].append((v.group(1), summary_before(lines, i)))
                continue
            if t['kind'] == 'interface':
                v = re.match(r'^\s+[\w<>\[\]]+ (\w+)(\(.*\));', line)
                if v: t['members'].append((v.group(1) + '()', summary_before(lines, i)))
                continue
            v = MEMBER.match(line)
            if v and v.group(4) not in (t['name'].split('.')[-1],):
                doc = summary_before(lines, i)
                if not doc:
                    for k in range(i, max(i - 4, 0), -1):
                        tip = re.search(r'\[Tooltip\("(.*?)"\)\]', lines[k])
                        if tip: doc = tip.group(1); break
                        if k < i and not lines[k].strip().startswith('['): break
                entry = (v.group(4) + ('()' if v.group(5).startswith('(') else ''), doc)
                if entry[0] not in [e[0] for e in t['members']]:
                    t['members'].append(entry)

types = [t for t in types if t['ns'] == 'UnknownPixel.Wormhole' or t['doc']]
out = ['# API reference', '', "The public types and their members, with the summaries of the sources. Components are added from **Add Component > Wormhole**,",
       'or from the **GameObject > Wormhole** and **Tools > Wormhole** menus.', '']
for t in sorted(types, key=lambda t: t['name'].lower()):
    out += ['## ' + t['name'], '', '*%s*, namespace `%s`' % (t['kind'], t['ns']), '']
    if t['doc']: out += [t['doc'], '']
    for name, doc in t['members']:
        out.append('- `%s`%s' % (name, ': ' + doc if doc else ''))
    if t['members']: out.append('')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'docs', 'api-reference.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out).rstrip() + '\n')
print(len(types), 'types:', ', '.join(sorted(t['name'] for t in types)))
print('without summary:', [t['name'] for t in types if not t['doc']])
