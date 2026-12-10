"""Gera data/es/vocab/*.json a partir do inglês (data/vocab) + traduções em tools/es/vocab/<cat>.txt.

Cada linha do .txt corresponde, na mesma ordem, a uma palavra do arquivo inglês:
    palavra em espanhol|frase de exemplo em espanhol|nota opcional (diferenças regionais)
Campos extras opcionais: "pt=..." troca a tradução da palavra e "ex=..." a tradução do exemplo.
A tradução em português (palavra e exemplo) é a mesma do inglês. A pronúncia sai de tools/es_pron.py.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from es_pron import pron

ROOT = os.path.join(HERE, '..', '..')
NAMES = {'phrasal-verbs': ('Verbos com preposição e pronome', '🧷')}

def main():
    cats = json.load(open(os.path.join(ROOT, 'data/vocab/categories.json')))['categories']
    out_dir = os.path.join(ROOT, 'data/es/vocab')
    os.makedirs(out_dir, exist_ok=True)
    out_cats = []
    missing = []
    total = 0
    for c in cats:
        src = os.path.join(HERE, 'vocab', c['id'] + '.txt')
        if not os.path.exists(src):
            missing.append(c['id'])
            continue
        en = json.load(open(os.path.join(ROOT, 'data/vocab', c['id'] + '.json')))
        lines = [l.rstrip('\n') for l in open(src, encoding='utf-8') if l.strip()]
        if len(lines) != len(en):
            raise SystemExit(f'{c["id"]}: {len(lines)} linhas, esperado {len(en)}')
        words = []
        for w, line in zip(en, lines):
            parts = line.split('|')
            if len(parts) < 2:
                raise SystemExit(f'{c["id"]}: linha sem exemplo: {line}')
            es, ex = parts[0].strip(), parts[1].strip()
            nw = {
                'slug': w['slug'], 'word': es, 'translation': w['translation'], 'pron': pron(es),
                'example': ex, 'exampleTranslation': w['exampleTranslation'],
                'difficulty': w.get('difficulty', 1), 'level': w.get('level', 'beginner'),
            }
            if w.get('emoji'):
                nw['emoji'] = w['emoji']
            for extra in parts[2:]:
                extra = extra.strip()
                if extra.startswith('pt='):
                    nw['translation'] = extra[3:]
                elif extra.startswith('ex='):
                    nw['exampleTranslation'] = extra[3:]
                elif extra:
                    nw['note'] = extra
            nw['en'] = w['word']
            words.append(nw)
        cid = 'es-' + c['id']
        json.dump(words, open(os.path.join(out_dir, cid + '.json'), 'w'), ensure_ascii=False, indent=0)
        name, emoji = NAMES.get(c['id'], (c['name'], c['emoji']))
        out_cats.append({'id': cid, 'name': name, 'emoji': emoji, 'count': len(words), 'slugs': [w['slug'] for w in words]})
        total += len(words)
    json.dump({'categories': out_cats}, open(os.path.join(out_dir, 'categories.json'), 'w'), ensure_ascii=False)
    print(f'{len(out_cats)} categorias, {total} palavras. Faltam: {", ".join(missing) or "nenhuma"}')

if __name__ == '__main__':
    main()
