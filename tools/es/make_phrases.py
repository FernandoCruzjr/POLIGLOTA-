"""Gera data/es/phrases.json (Treino de fala em espanhol).
Base: tools/phrases_src/*.json (situações, subtemas, níveis e tradução em português).
Cada linha de tools/es/phrases/<situação>.txt é a frase em espanhol, na mesma ordem;
um segundo campo opcional ("|...") troca a tradução em português.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from es_pron import pron
ROOT = os.path.join(HERE, '..', '..')
ORDER = ["aeroporto", "imigracao", "hotel", "restaurante", "transporte", "direcoes", "passeios", "compras", "emergencias", "conversa"]
SHIELD = [
    ("Perdón, mi español no es muy bueno.", "Desculpe, meu espanhol não é muito bom."),
    ("¿Puede hablar más despacio, por favor?", "Pode falar mais devagar, por favor?"),
    ("¿Me lo puede repetir, por favor?", "Pode repetir, por favor?"),
    ("¿Cómo se dice esto en español?", "Como se diz isso em espanhol?"),
    ("¿Me lo puede escribir, por favor?", "Pode escrever, por favor?"),
    ("No entiendo. ¿Me lo muestra?", "Não entendi. Pode me mostrar?"),
    ("¿Qué significa esta palabra?", "O que significa esta palavra?"),
    ("Un momento, por favor. Estoy pensando.", "Um momento, por favor. Estou pensando."),
    ("Hablo portugués. ¿Usted me entiende?", "Eu falo português. O senhor me entende?"),
]
cats = []
for cid in ORDER:
    d = json.load(open(os.path.join(ROOT, 'tools', 'phrases_src', f'{cid}.json')))
    lines = [l.rstrip('\n') for l in open(os.path.join(HERE, 'phrases', f'{cid}.txt'), encoding='utf-8') if l.strip()]
    assert len(lines) == len(d['phrases']), (cid, len(lines))
    out = []
    for i, (p, line) in enumerate(zip(d['phrases'], lines)):
        parts = line.split('|')
        es = parts[0].strip()
        q = {'en': es, 'pt': parts[1].strip() if len(parts) > 1 and parts[1].strip() else p['pt'],
             'sub': p.get('sub'), 'level': p.get('level', 1), 'pron': pron(es), 'id': f'es-{cid}.{i}'}
        if p.get('hear'):
            q['hear'] = True
        out.append(q)
    cats.append({'id': cid, 'name': d['name'], 'emoji': d['emoji'], 'phrases': out})
cats.append({'id': 'escudo', 'name': 'Frases-escudo', 'emoji': '🛡️', 'phrases': [
    {'id': f'es-escudo.{i}', 'en': e, 'pt': p, 'pron': pron(e), 'sub': 'Quando der branco', 'level': 1} for i, (e, p) in enumerate(SHIELD)]})
os.makedirs(os.path.join(ROOT, 'data', 'es'), exist_ok=True)
json.dump({'situations': cats}, open(os.path.join(ROOT, 'data', 'es', 'phrases.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('frases:', len(cats), 'situações,', sum(len(c['phrases']) for c in cats), 'frases')
