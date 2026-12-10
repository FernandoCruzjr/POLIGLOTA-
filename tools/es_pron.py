"""Pronúncia "Leia assim" do espanhol para quem fala português.

Gera automaticamente a pronúncia rioplatense (Argentina e Uruguai):
sílabas separadas por hífen e a sílaba forte em MAIÚSCULAS.

    >>> pron("¿Dónde está el baño?")
    'DON-de es-TA el BA-nho?'

Regras usadas (veja também a tela Perfil → Como ler a pronúncia):
  ll / y + vogal -> "sh" (yo -> sho, calle -> KA-she)
  j, g + e/i     -> "rr" (de garganta, como em "carro")
  ch -> "tch", ñ -> "nh", qu -> "k", c + e/i e z -> "s", v -> "b", h mudo
"""
import re
import unicodedata

STRONG = set('aeoáéó')
WEAK = set('iuü')
ACC = {'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u'}
VOWELS = set('aeiouáéíóúü')
INSEP = {'pr', 'br', 'tr', 'dr', 'cr', 'gr', 'fr', 'pl', 'bl', 'cl', 'gl', 'fl', 'kr', 'kl', 'tl'}

# Palavras átonas de uma sílaba (ficam em minúsculas).
ATONAS = set('''el la lo los las un una unos unas de del al a en y e o u ni que me te se le les nos os mi mis tu tus su sus
por con sin para tan muy pues si cuan mas porque como cuando donde'''.split())

# Estrangeirismos comuns: pronúncia fixa.
FIXED = {
    'wifi': 'UAI-fai', 'wi-fi': 'UAI-fai', 'ok': 'o-KEI', 'okay': 'o-KEI', 'email': 'I-meil', 'e-mail': 'I-meil',
    'show': 'TCHOU', 'shopping': 'TCHO-pin', 'online': 'on-LAIN', 'check-in': 'tche-KIN', 'checkin': 'tche-KIN',
    'check-out': 'tche-KAUT', 'free': 'FRI', 'shop': 'TCHOP', 'taxi': 'TAK-si', 'web': 'UEB', 'mail': 'MEIL',
    'whatsapp': 'GUA-tsap', 'jeans': 'SHINS', 'hobby': 'RRO-bi', 'sandwich': 'SAN-guitch', 'software': 'SOF-guer',
    'hardware': 'RRARD-guer', 'internet': 'in-ter-NET', 'blog': 'BLOG', 'chat': 'TCHAT', 'link': 'LINK', 'app': 'AP',
    'pizza': 'PIT-sa', 'hot': 'RROT', 'dog': 'DOG', 'hot-dog': 'rrot-DOG', 'pancho': 'PAN-tcho', 'rugby': 'RRUG-bi',
    'golf': 'GOLF', 'surf': 'SURF', 'stand': 'is-TAND', 'zoom': 'SUM', 'selfie': 'SEL-fi', 'smartphone': 'is-MART-fon',
    'tablet': 'TA-blet', 'mouse': 'MAUS', 'click': 'KLIK', 'clic': 'KLIK', 'ticket': 'TI-ket', 'delivery': 'de-LI-be-ri',
    'parking': 'PAR-kin', 'kiosco': 'KIOS-ko', 'whisky': 'GUIS-ki', 'stop': 'is-TOP', 'jacuzzi': 'sha-KU-si',
}


def strip_acc(s):
    return ''.join(ACC.get(ch, ch) for ch in s)


def units(word):
    """Divide a palavra em unidades (vogais e consoantes, com dígrafos juntos)."""
    out = []
    i = 0
    w = word
    while i < len(w):
        two = w[i:i + 2]
        three = w[i:i + 3]
        if two in ('ch', 'll', 'rr'):
            out.append(('C', two)); i += 2; continue
        if two == 'qu' and i + 2 < len(w) and w[i + 2] in 'eiéí':
            out.append(('C', 'qu')); i += 2; continue
        if two == 'gu' and i + 2 < len(w) and w[i + 2] in 'eiéí':
            out.append(('C', 'gu')); i += 2; continue
        ch = w[i]
        if ch == 'y':
            nxt = w[i + 1] if i + 1 < len(w) else ''
            prev_is_v = bool(out) and out[-1][0] == 'V'
            if nxt and nxt in VOWELS:
                out.append(('C', 'y'))
            else:
                out.append(('V', 'y' if prev_is_v else 'i'))
            i += 1; continue
        if ch in VOWELS:
            out.append(('V', ch))
        elif ch.isalpha():
            out.append(('C', ch))
        i += 1
    return out


def is_strong(v):
    return v in STRONG


def syllabify(word):
    us = units(word)
    if not us:
        return []
    # Agrupa vogais em núcleos, separando hiatos.
    groups = []  # lista de ('V', [vogais]) ou ('C', letra)
    for kind, val in us:
        if kind == 'V' and groups and groups[-1][0] == 'V':
            prev = groups[-1][1][-1]
            a, b = prev, val
            hiatus = (is_strong(a) and is_strong(b)) or a in 'íú' or b in 'íú' or (a == b)
            if a == 'y':
                hiatus = True
            if hiatus:
                groups.append(('V', [val]))
            else:
                groups[-1][1].append(val)
        else:
            groups.append((kind, [val] if kind == 'V' else val))
    # Monta sílabas: consoantes entre núcleos.
    sylls = []
    cur = ''
    i = 0
    n = len(groups)
    # índices dos núcleos
    nuclei = [k for k, g in enumerate(groups) if g[0] == 'V']
    if not nuclei:
        return [''.join(g[1] for g in groups)]
    # consoantes iniciais vão para a primeira sílaba
    pos = 0
    pieces = []
    for idx, nk in enumerate(nuclei):
        # consoantes entre o núcleo anterior e este
        start = (nuclei[idx - 1] + 1) if idx else 0
        cons = [groups[k][1] for k in range(start, nk)]
        nucleus = ''.join(groups[nk][1])
        if idx == 0:
            onset = ''.join(cons)
            pieces.append([onset, nucleus, ''])
            continue
        # divide cons entre a coda anterior e o ataque atual
        if len(cons) == 0:
            coda, onset = [], []
        elif len(cons) == 1:
            coda, onset = [], cons
        elif len(cons) == 2:
            if (cons[0] + cons[1]) in INSEP:
                coda, onset = [], cons
            else:
                coda, onset = cons[:1], cons[1:]
        elif len(cons) == 3:
            if (cons[1] + cons[2]) in INSEP:
                coda, onset = cons[:1], cons[1:]
            else:
                coda, onset = cons[:2], cons[2:]
        else:
            coda, onset = cons[:2], cons[2:]
        pieces[-1][2] += ''.join(coda)
        pieces.append([''.join(onset), nucleus, ''])
    # consoantes finais
    last = nuclei[-1]
    pieces[-1][2] += ''.join(groups[k][1] for k in range(last + 1, n))
    return [''.join(p) for p in pieces]


def stress_index(word, sylls):
    for i, s in enumerate(sylls):
        if any(c in 'áéíóú' for c in s):
            return i
    if len(sylls) == 1:
        return 0
    last = word[-1]
    if last in 'aeiouns' or last == 'y' and False:
        return len(sylls) - 2
    return len(sylls) - 1


def sound(syl, first_in_word, prev_syl_end):
    s = syl
    out = ''
    i = 0
    while i < len(s):
        two = s[i:i + 2]
        ch = s[i]
        nxt = s[i + 1] if i + 1 < len(s) else ''
        if two == 'ch':
            out += 'tch'; i += 2; continue
        if two == 'll':
            out += 'sh'; i += 2; continue
        if two == 'rr':
            out += 'rr'; i += 2; continue
        if two == 'qu':
            out += 'k'; i += 2; continue
        if two == 'gu' and nxt == 'u' and i + 2 < len(s) and s[i + 2] in 'eiéí':
            out += 'gu'; i += 2; continue
        if ch == 'y':
            out += 'sh' if nxt and nxt in VOWELS else 'i'
        elif ch == 'ñ':
            out += 'nh'
        elif ch == 'j':
            out += 'rr' if nxt else ('' if i == len(s) - 1 else 'rr')
        elif ch == 'g':
            out += 'rr' if nxt and nxt in 'eiéí' else 'g'
        elif ch == 'c':
            out += 's' if nxt and nxt in 'eiéí' else 'k'
        elif ch == 'z':
            out += 's'
        elif ch == 'v':
            out += 'b'
        elif ch == 'h':
            out += ''
        elif ch == 'x':
            out += 'ks'
        elif ch == 'w':
            out += 'u'
        elif ch == 'k':
            out += 'k'
        elif ch == 'r':
            # r forte no começo da palavra ou depois de n, l, s
            if i == 0 and (first_in_word or prev_syl_end in ('n', 'l', 's')):
                out += 'rr'
            else:
                out += 'r'
        elif ch == 'ü':
            out += 'ü'
        else:
            out += ch
        i += 1
    return strip_acc(out)


def word_pron(w):
    low = w.lower()
    if low in FIXED:
        return FIXED[low]
    if not re.search('[a-záéíóúüñ]', low):
        return w
    sylls = syllabify(low.replace('x', 'ks'))
    if not sylls:
        return w
    st = stress_index(low, sylls)
    out = []
    for i, s in enumerate(sylls):
        p = sound(s, i == 0, sylls[i - 1][-1] if i else '')
        if i == st and (len(sylls) > 1 or low not in ATONAS):
            p = p.upper()
        out.append(p)
    return '-'.join(out)


TOKEN = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+(?:-[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+)?|\d+|[^\sA-Za-zÁÉÍÓÚÜÑáéíóúüñ\d]+|\s+")


def pron(text):
    text = text.replace('¿', '').replace('¡', '')
    out = []
    for tok in TOKEN.findall(text):
        if tok[0].isalpha():
            if tok.lower() in FIXED:
                out.append(FIXED[tok.lower()])
            elif '-' in tok:
                out.append(' '.join(word_pron(p) for p in tok.split('-')))
            else:
                out.append(word_pron(tok))
        else:
            out.append(tok)
    return re.sub(r'\s+', ' ', ''.join(out)).strip()


if __name__ == '__main__':
    import sys
    tests = sys.argv[1:] or ['¿Dónde está el baño?', 'Yo me llamo Fernando.', 'calle', 'guitarra', 'aeropuerto', 'ciudad',
                             'gente', 'jugo', 'cerveza', 'chau', 'pingüino', 'país', 'leer', 'hoy', 'muy bien', 'quiero',
                             'Buenos Aires', 'colectivo', 'frutilla', 'Hola, ¿cómo andás?', 'perro', 'Enrique', 'israelí',
                             'construcción', 'instrumento', 'transporte', 'Uruguay', 'reloj', 'ahora', 'búho', 'oído']
    for t in tests:
        print(t, '->', pron(t))
