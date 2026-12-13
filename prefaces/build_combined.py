#!/usr/bin/env python3
# Build consolidated single-file editions of the PW (Böhtlingk, Sanskrit-Wörterbuch
# in kürzerer Fassung, 1879) front matter from the per-page pwprefNN.* files.
# Data-driven: reads each page's YAML — no hardcoded page list.
# Run from the prefaces/ directory:  python build_combined.py   (or:  DICT=pw python build_combined.py)
import sys, os, re, glob
sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.environ.get('DICT', 'pw')
# (suffix, outfile, doc title, page-word, src-word)
LANGS = {
  'de': ('.md',    f'{CODE}pref_all.de.md', 'Front matter — complete (German, source language)', 'Page', 'Source'),
  'en': ('.en.md', f'{CODE}pref_all.en.md', 'Front matter — complete (English)',                 'Page', 'Source (scan)'),
  'ru': ('.ru.md', f'{CODE}pref_all.ru.md', 'Предварительные материалы — полностью (русский)',    'Страница', 'Источник (скан)'),
}
def split(text):  # drop opening YAML block + first H1; return (meta, body)
    meta={}; L=text.splitlines(); i=0
    # A dated _Created…_ header may precede the YAML block (header pass).
    while i<len(L) and i<5 and L[i].strip()!='---' and not L[i].strip().startswith('# '):
        i+=1
    if i<len(L) and L[i].strip()=='---':
        i+=1
        while i<len(L) and L[i].strip()!='---':
            m=re.match(r'\s*([A-Za-z_]+):\s*(.*)$', L[i])
            if m: meta[m.group(1)]=m.group(2).strip()
            i+=1
        i+=1
    while i<len(L) and not L[i].strip(): i+=1
    if i<len(L) and L[i].lstrip().startswith('# '): i+=1
    while i<len(L) and not L[i].strip(): i+=1
    body=L[i:]
    # The byline is per-file metadata (header pass), not front-matter content.
    while body and (not body[-1].strip() or body[-1].strip()=='_Dr. Mārcis Gasūns_'): body.pop()
    return meta, '\n'.join(body).rstrip()
def slug(s):
    s=re.sub(r'[^\w\s-]','',s.lower(),flags=re.UNICODE); return re.sub(r'\s+','-',s.strip())
def keep_header(path):  # preserve the dated header the md contract requires
    if not os.path.exists(path): return ''
    first=open(path,encoding='utf-8').readline().rstrip('\n')
    return first+'\n\n' if re.match(r'^_Created: .*_$', first) else ''
def keep_footer(path):  # preserve the byline the md contract requires
    if not os.path.exists(path): return ''
    lines=open(path,encoding='utf-8').read().rstrip('\n').splitlines()
    return '\n'+lines[-1] if lines and lines[-1].strip()=='_Dr. Mārcis Gasūns_' else ''
INDEX_URL='https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/README.md'
pages = sorted(glob.glob(os.path.join(HERE, f'{CODE}pref[0-9][0-9].md')))
for lang,(suf,outname,title,pw,srcw) in LANGS.items():
    out=[f'# {title}\n', f'Per-page files: `{CODE}prefNN{suf}`. Index: [README.md]({INDEX_URL}).\n', '## Contents\n']
    body=[]
    for de in pages:
        nn=re.search(r'(\d\d)\.md$', de).group(1)
        src=de[:-3]+suf if suf!='.md' else de
        if not os.path.exists(src): continue
        meta,txt=split(open(src,encoding='utf-8').read())
        h=f'{pw} {nn} — {meta.get("source_page","")} (vol. {meta.get("volume","?")})'
        out.append(f'- [{h}](#{slug(h)})')
        txt=re.sub(r'(?m)^(#{1,5})(\s)', r'#\1\2', txt)  # demote in-body headings
        body.append(f'\n---\n\n## {h}\n\n<sub>{srcw}: [{meta.get("source_scan","")}]({meta.get("source_url","")})</sub>\n\n{txt}\n')
    target=os.path.join(HERE,outname)
    head, foot = keep_header(target), keep_footer(target)
    open(target,'w',encoding='utf-8').write(head+'\n'.join(out+body).rstrip()+'\n'+foot+'\n')
    print('wrote', outname)
