"""Gera data/es/dict.json (dicionário de toque espanhol → português).
Fontes: palavras isoladas do vocabulário, kids e marinha + tools/es/dict_manual.txt ("palavra|tradução")."""
import json, glob, re, os, collections, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
KEYS = {"en", "text", "say", "titleEn", "sound", "end", "start", "word", "example", "ex"}
ARTS = r'^(el|la|los|las|un|una|unos|unas)\s+'

def texts():
    out = []
    def walk(o):
        if isinstance(o, dict):
            if o.get('lang') == 'pt':
                return
            for k, v in o.items():
                if k == 'en' and 'word' in o: continue
                if k == 'start' and isinstance(v, str) and '.' in v: continue
                if k in KEYS and isinstance(v, str): out.append(v)
                else: walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    for f in glob.glob(os.path.join(ROOT, 'data/es/**/*.json'), recursive=True):
        if f.endswith('dict.json'): continue
        walk(json.load(open(f)))
    return out

def tokens(t):
    for w in re.findall(r"[^\W\d_]+", t):
        yield w.lower()

def seed():
    d = {}
    def add(term, tr):
        if not tr: return
        for part in term.split('/'):
            p = re.sub(r'\(.*?\)', '', part).strip(' ¡!¿?.,').lower()
            p = re.sub(ARTS, '', p)
            if p and ' ' not in p and p not in d:
                d[p] = tr.split(' / ')[0].strip() if len(tr) > 40 else tr.strip()
    for f in glob.glob(os.path.join(ROOT, 'data/es/vocab/es-*.json')):
        for w in json.load(open(f)):
            add(w['word'], w['translation'])
    nv = json.load(open(os.path.join(ROOT, 'data/es/navy.json')))
    for c in nv['categories']:
        for w in c['words']:
            add(w['en'], w['pt'])
    k = json.load(open(os.path.join(ROOT, 'data/es/kids.json')))
    for c in k['categories']:
        for it in c.get('items', []):
            if it.get('en') and it.get('pt'):
                add(it['en'], it['pt'])
    return d

def manual():
    d = {}
    p = os.path.join(HERE, 'dict_manual.txt')
    if os.path.exists(p):
        for l in open(p, encoding='utf-8'):
            l = l.strip()
            if l and not l.startswith('#') and '|' in l:
                a, b = l.split('|', 1)
                d[a.strip().lower()] = b.strip()
    return d

def main():
    d = seed()
    d.update(manual())
    cnt = collections.Counter(w for t in texts() for w in tokens(t))
    json.dump(dict(sorted(d.items())), open(os.path.join(ROOT, 'data/es/dict.json'), 'w'), ensure_ascii=False, indent=0)
    import unicodedata
    def has(w):
        if w in d: return True
        plain = unicodedata.normalize('NFD', w); plain = ''.join(c for c in plain if unicodedata.category(c) != 'Mn')
        tries = [plain, re.sub('es$', '', w), re.sub('s$', '', w), re.sub('ces$', 'z', w), re.sub('a$', 'o', w), re.sub('as$', 'o', w), re.sub('os$', 'o', w),
                 re.sub('(me|te|se|lo|la|le|nos|les|los|las)$', '', w), re.sub('ito$', 'o', w), re.sub('ita$', 'a', w)]
        return any(t and t != w and t in d for t in tries)
    miss = [(w, n) for w, n in cnt.most_common() if not has(w)]
    tot = sum(cnt.values()); cov = sum(n for w, n in cnt.items() if has(w))
    print(f'{len(d)} entradas; tokens únicos {len(cnt)}; faltam {len(miss)}; cobertura {cov/tot:.1%}')
    if '-m' in sys.argv:
        open('/tmp/es/missing.txt', 'w').write('\n'.join(f'{w}\t{n}' for w, n in miss))

if __name__ == '__main__':
    main()
