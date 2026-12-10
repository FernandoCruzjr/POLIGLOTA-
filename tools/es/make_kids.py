"""Gera data/es/kids.json (Área Kids em espanhol) a partir de data/kids.json.
Cada área tem tools/es/kids/<área>.txt com "palavra|frase|som do bicho" na mesma ordem do inglês.
Os números são gerados aqui (cardinais, centenas, ordinais e frações em espanhol)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from es_pron import pron
ROOT = os.path.join(HERE, '..', '..')

NAMES_ES = {'animais': 'Animales', 'cores': 'Colores', 'numeros': 'Números', 'cozinha': 'Cocina', 'quarto': 'Dormitorio', 'banheiro': 'Baño',
            'sala': 'Living', 'cumprimentos': 'Saludos', 'verbos': 'Verbos', 'emocoes': 'Emociones', 'horas': 'La hora', 'dias': 'Días de la semana',
            'meses': 'Meses', 'estacoes': 'Estaciones', 'clima': 'El tiempo', 'natureza': 'Naturaleza'}

U = ['cero', 'uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce', 'trece', 'catorce', 'quince',
     'dieciséis', 'diecisiete', 'dieciocho', 'diecinueve', 'veinte', 'veintiuno', 'veintidós', 'veintitrés', 'veinticuatro', 'veinticinco',
     'veintiséis', 'veintisiete', 'veintiocho', 'veintinueve']
TENS = {3: 'treinta', 4: 'cuarenta', 5: 'cincuenta', 6: 'sesenta', 7: 'setenta', 8: 'ochenta', 9: 'noventa'}
HUND = {2: 'doscientos', 3: 'trescientos', 4: 'cuatrocientos', 5: 'quinientos', 6: 'seiscientos', 7: 'setecientos', 8: 'ochocientos', 9: 'novecientos'}

def num_es(n):
    if n < 30: return U[n]
    if n < 100:
        t, u = divmod(n, 10)
        return TENS[t] if not u else f'{TENS[t]} y {U[u]}'
    if n == 100: return 'cien'
    if n % 100 == 0 and n < 1000: return HUND[n // 100]
    return {1000: 'mil', 10000: 'diez mil', 1000000: 'un millón'}[n]

ORD = {1: 'primero', 2: 'segundo', 3: 'tercero', 4: 'cuarto', 5: 'quinto', 6: 'sexto', 7: 'séptimo', 8: 'octavo', 9: 'noveno', 10: 'décimo',
       11: 'undécimo', 12: 'duodécimo', 13: 'decimotercero', 14: 'decimocuarto', 15: 'decimoquinto', 16: 'decimosexto', 17: 'decimoséptimo',
       18: 'decimoctavo', 19: 'decimonoveno', 20: 'vigésimo', 21: 'vigésimo primero', 22: 'vigésimo segundo', 23: 'vigésimo tercero',
       30: 'trigésimo', 31: 'trigésimo primero'}
FRAC = {'half': 'la mitad', 'one third': 'un tercio', 'one quarter': 'un cuarto', 'a dozen': 'una docena'}
SAY_N = {10: ('¡Sé contar hasta diez!', 'Eu sei contar até dez!'), 20: ('¡Sé contar hasta veinte!', 'Eu sei contar até vinte!'),
         50: ('¡Sé contar hasta cincuenta!', 'Eu sei contar até cinquenta!'), 100: ('¡Sé contar hasta cien!', 'Eu sei contar até cem!'),
         1000: ('¡Mil estrellas en el cielo!', 'Mil estrelas no céu!'), 1000000: ('¡Tengo un millón de ideas!', 'Eu tenho um milhão de ideias!')}
SAY_O = {1: ('Soy el primero de la fila.', 'Eu sou o primeiro da fila.'), 2: ('Soy el segundo de la fila.', 'Eu sou o segundo da fila.'),
         3: ('Soy el tercero de la fila.', 'Eu sou o terceiro da fila.')}
LABEL_O = lambda n: f'{n}º'

def numbers(items):
    out = []
    for it in items:
        it = dict(it)
        if it.get('ordinal'):
            es = ORD[it['n']]
            it['label'] = LABEL_O(it['n'])
            say, sayPt = SAY_O.get(it['n'], (es, None))
        elif it['en'] in FRAC:
            es = FRAC[it['en']]
            say, sayPt = ('¡La mitad para mí, la mitad para vos!', 'Metade para mim, metade para você!') if it['en'] == 'half' else (es, None)
        else:
            es = num_es(it['n'])
            say, sayPt = SAY_N.get(it['n'], (es, None))
            if it.get('label') and it['n'] >= 1000:
                it['label'] = {1000: '1.000', 10000: '10.000', 1000000: '1M'}[it['n']]
        it.update({'en': es, 'pron': pron(es), 'say': say, 'sayPt': sayPt, 'id': 'es-' + it['id']})
        out.append(it)
    return out

def main():
    src = json.load(open(os.path.join(ROOT, 'data', 'kids.json')))
    cats = []
    for c in src['categories']:
        nc = {k: v for k, v in c.items() if k != 'items'}
        nc['nameEn'] = NAMES_ES[c['id']]
        if c['id'] == 'numeros':
            nc['items'] = numbers(c['items'])
            cats.append(nc)
            continue
        lines = [l.rstrip('\n') for l in open(os.path.join(HERE, 'kids', c['id'] + '.txt'), encoding='utf-8') if l.strip()]
        assert len(lines) == len(c['items']), (c['id'], len(lines), len(c['items']))
        items, seen = [], set()
        for it, line in zip(c['items'], lines):
            parts = line.split('|')
            es = parts[0].strip()
            assert es not in seen, (c['id'], es)
            seen.add(es)
            n = dict(it)
            n['en'] = es
            n['pron'] = pron(es)
            n['say'] = parts[1].strip() if len(parts) > 1 and parts[1].strip() else (es if it.get('say') else it.get('say'))
            if 'sound' in it:
                n['sound'] = parts[2].strip() if len(parts) > 2 and parts[2].strip() else None
            n['id'] = 'es-' + it['id']
            items.append(n)
        nc['items'] = items
        cats.append(nc)
    json.dump({'categories': cats}, open(os.path.join(ROOT, 'data', 'es', 'kids.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print('kids:', {c['id']: len(c['items']) for c in cats}, 'total', sum(len(c['items']) for c in cats))

if __name__ == '__main__':
    main()
