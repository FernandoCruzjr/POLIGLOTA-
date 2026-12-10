"""Gera data/es/navy.json: vocabulário naval em espanhol + intercâmbios com marinhas hispânicas.

Vocabulário: tools/es/navy_vocab_es.txt, alinhado por ordem com as categorias de data/navy.json
("## id|nome|descrição" e depois "termo|exemplo|pt=...|ex=...|nota").
Os campos continuam se chamando en/pt/ex/exPt para o app reaproveitar a mesma tela.
"""
import json, os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from es_pron import pron

ROOT = os.path.join(HERE, '..', '..')


def slug(s):
    s = unicodedata.normalize('NFKD', s.split('/')[0]).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\(.*?\)', '', s)
    s = re.sub(r'^(el|la|los|las) ', '', s.strip())
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-') or 'x'


def vocab():
    en = json.load(open(os.path.join(ROOT, 'data/navy.json')))
    secs, cur = {}, None
    for l in open(os.path.join(HERE, 'navy_vocab_es.txt'), encoding='utf-8'):
        l = l.rstrip('\n')
        if not l.strip():
            continue
        if l.startswith('##'):
            cid, name, desc = [x.strip() for x in l[2:].split('|', 2)]
            cur = secs[cid] = {'name': name, 'desc': desc, 'lines': []}
            continue
        cur['lines'].append(l.split('|'))
    cats = []
    for c in en['categories']:
        s = secs[c['id']]
        if len(s['lines']) != len(c['words']):
            raise SystemExit(f"{c['id']}: {len(s['lines'])} linhas, esperado {len(c['words'])}")
        words, seen = [], set()
        for w, parts in zip(c['words'], s['lines']):
            term, ex = parts[0].strip(), parts[1].strip()
            sid = slug(term)
            while sid in seen:
                sid += '-2'
            seen.add(sid)
            nw = {'id': f"es-{c['id']}.{sid}", 'en': term, 'pt': w['pt'], 'pron': pron(term),
                  'ex': ex, 'exPt': w['exPt']}
            for extra in parts[2:]:
                extra = extra.strip()
                if extra.startswith('pt='):
                    nw['pt'] = extra[3:]
                elif extra.startswith('ex='):
                    nw['exPt'] = extra[3:]
                elif extra:
                    nw['note'] = extra
            words.append(nw)
        cats.append({'id': c['id'], 'name': s['name'], 'emoji': c['emoji'], 'desc': s['desc'], 'words': words})
    return cats


# ---------- Intercâmbios ----------

def N(es, pt):
    return {'who': 'npc', 'en': es, 'pt': pt}


def O(es, pt, score, fb, react=None):
    o = {'en': es, 'pt': pt, 'score': score, 'fb': fb}
    if react:
        o['react'] = {'en': react[0], 'pt': react[1]}
    return o


def Y(hint, *opts):
    return {'who': 'you', 'hint': hint, 'options': list(opts)}


def K(*pairs):
    return [{'en': a, 'pt': b} for a, b in pairs]


EXCHANGES = [
    dict(id='es-bienvenida-chile', flag='🇨🇱', country='Chile', navy='Armada de Chile',
         partner='Teniente Primero Catalina Rojas', role='Oficial de guardia de la fragata Almirante Lynch',
         accent='es-CL', level=1, title='Bienvenido a bordo',
         setting='Porto de Valparaíso. Você foi convidado a visitar uma fragata chilena e chega à planchada (prancha de embarque).',
         steps=[
             N('¡Buenos días! Bienvenido a la fragata Almirante Lynch. ¿En qué lo puedo ayudar?',
               'Bom dia! Bem-vindo à fragata Almirante Lynch. Em que posso ajudá-lo?'),
             Y('Cumprimente, diga quem você é e peça permissão para subir a bordo.',
               O('Buenos días, Teniente. Soy el Teniente Costa, de la Marina de Brasil. ¿Permiso para subir a bordo?',
                 'Bom dia, Tenente. Sou o Tenente Costa, da Marinha do Brasil. Permissão para subir a bordo?', 2,
                 'Perfeito: cumprimento, identificação e a fórmula de embarque.'),
               O('¡Hola! ¿Puedo entrar al barco?', 'Oi! Posso entrar no barco?', 1,
                 'Ela entende, mas soa informal. Navio de guerra é "buque", e a fórmula é "¿Permiso para subir a bordo?".',
                 ('Je, es un buque, pero claro. Usted debe ser nuestro invitado de la Marina de Brasil.',
                  'Rs, é um navio, mas claro. O senhor deve ser o nosso convidado da Marinha do Brasil.')),
               O('Quiero embarcar ahora.', 'Quero embarcar agora.', 0,
                 'Soa como ordem. Peça permissão: "¿Permiso para subir a bordo?".',
                 ('¿Perdón? ¿Me dice su nombre y a quién viene a ver?', 'Perdão? Pode me dizer seu nome e quem veio ver?'))),
             N('Permiso concedido. ¡Bienvenido a bordo, Teniente! El Comandante lo está esperando. ¿Es su primera vez en un buque chileno?',
               'Permissão concedida. Bem-vindo a bordo, Tenente! O Comandante está esperando. É a sua primeira vez num navio chileno?'),
             Y('Diga que é a primeira vez e que está muito contente.',
               O('Sí, es mi primera vez. Estoy muy contento de estar acá.', 'Sim, é a minha primeira vez. Estou muito contente de estar aqui.', 2,
                 'Natural e educado. No Chile se diz tanto "acá" quanto "aquí".'),
               O('Sí, primera vez. Estoy muy embarazado.', 'Sim, primeira vez. Estou muito "embarazado".', 0,
                 'Cuidado! "Embarazado" significa grávido. Para vergonha diga "me da vergüenza"; para alegria, "estoy contento".',
                 ('Ja, ja… creo que quiso decir "contento". ¡No se preocupe, pasa siempre!',
                  'Ha, ha… acho que quis dizer "contente". Não se preocupe, acontece sempre!')),
               O('Sí, es la primera vez.', 'Sim, é a primeira vez.', 1, 'Correto, mas seco. Acrescente como você se sente.')),
             N('¡Qué bueno! Antes de ir a la cámara, ¿quiere conocer el puente? Le muestro el buque.',
               'Que bom! Antes de ir para a praça-d\'armas, quer conhecer o passadiço? Eu lhe mostro o navio.'),
             Y('Aceite o convite com entusiasmo.',
               O('¡Me encantaría, muchas gracias!', 'Eu adoraria, muito obrigado!', 2, 'Perfeito e caloroso.'),
               O('Sí, bueno.', 'Sim, tá.', 1, 'Funciona, mas parece desinteresse. "Me encantaría" mostra gratidão.'),
               O('No es necesario.', 'Não é necessário.', 0, 'Recusar um convite do anfitrião soa mal. Aceite com "me encantaría".',
                 ('Ah… bueno, como quiera. Vamos directo a la cámara entonces.', 'Ah… bom, como quiser. Vamos direto à praça-d\'armas então.'))),
             N('Este es el puente. ¿Y usted qué cargo tiene en su buque?', 'Este é o passadiço. E qual é a sua função no seu navio?'),
             Y('Diga que é o oficial de navegação de uma fragata.',
               O('Soy el oficial de navegación de una fragata, en Río de Janeiro.', 'Sou o oficial de navegação de uma fragata, no Rio de Janeiro.', 2,
                 'Claro e completo.'),
               O('Yo trabajo con mapas.', 'Eu trabalho com mapas.', 1, 'No mar se diz "cartas náuticas", e o cargo é "oficial de navegación".'),
               O('Soy navegador de la Marinha.', 'Sou navegador da Marinha.', 1, '"Marinha" é português: em espanhol é "Marina" (ou "Armada").',
                 ('Ah, navegante. ¡Entonces le va a gustar nuestra carta electrónica!', 'Ah, navegador. Então vai gostar da nossa carta eletrônica!'))),
             N('¡Excelente! Acá está el Comandante. Mi Comandante, le presento al Teniente Costa, de la Marina de Brasil.',
               'Excelente! Aqui está o Comandante. Meu Comandante, apresento-lhe o Tenente Costa, da Marinha do Brasil.'),
             Y('Cumprimente o Comandante com respeito.',
               O('Mi Comandante, es un honor conocerlo. Muchas gracias por la invitación.', 'Meu Comandante, é uma honra conhecê-lo. Muito obrigado pelo convite.', 2,
                 'Ótimo. Nas marinhas hispânicas se usa "mi Comandante" para um superior.'),
               O('Hola, ¿qué tal?', 'Oi, tudo bem?', 0, 'Informal demais para um comandante. Use "Mi Comandante, es un honor conocerlo".',
                 ('Buenos días, Teniente.', 'Bom dia, Tenente.')),
               O('Mucho gusto, Comandante.', 'Muito prazer, Comandante.', 1, 'Educado. Com "es un honor" e um agradecimento fica ainda melhor.')),
             N('El honor es nuestro. Bienvenido, Teniente. ¡Pase a la cámara a tomar un café!',
               'A honra é nossa. Bem-vindo, Tenente. Venha à praça-d\'armas tomar um café!'),
         ],
         keys=K(('¿Permiso para subir a bordo?', 'Permissão para subir a bordo?'),
                ('Permiso concedido.', 'Permissão concedida.'),
                ('Me encantaría.', 'Eu adoraria.'),
                ('Mi Comandante, es un honor conocerlo.', 'Meu Comandante, é uma honra conhecê-lo.'),
                ('embarazado = grávido (falso amigo!)', 'para vergonha: "me da vergüenza"'))),

    dict(id='es-radio-argentina', flag='🇦🇷', country='Argentina', navy='Armada Argentina',
         partner='Cabo Principal Martín Giménez', role='Operador de radio del destructor ARA Sarandí',
         accent='es-AR', level=2, title='Contacto por VHF',
         setting='Você está de serviço no passadiço durante o exercício Fraterno, ao largo de Mar del Plata. Um destróier argentino chama no canal 16.',
         steps=[
             N('Buque de guerra brasileño, buque de guerra brasileño, aquí destructor ARA Sarandí, canal uno-seis, cambio.',
               'Navio de guerra brasileiro, navio de guerra brasileiro, aqui é o contratorpedeiro ARA Sarandí, canal 16, câmbio.'),
             Y('Responda identificando-se e mostrando que está na escuta.',
               O('ARA Sarandí, aquí fragata brasileña Liberal, lo copio fuerte y claro, cambio.', 'ARA Sarandí, aqui é a fragata brasileira Liberal, recebo alto e claro, câmbio.', 2,
                 'Perfeito: chamou, identificou-se, avaliou o sinal e passou a palavra.'),
               O('Hola, Sarandí, acá Liberal.', 'Oi, Sarandí, aqui Liberal.', 1, 'Entende-se, mas no rádio falta "cambio" para passar a palavra.',
                 ('Liberal, Sarandí. Lo copio. Cambio.', 'Liberal, Sarandí. Recebo. Câmbio.')),
               O('¿Qué quiere?', 'O que quer?', 0, 'Sem identificação e grosseiro. Responda com o nome do navio e "cambio".',
                 ('Estación que llama, identifíquese, cambio.', 'Estação que chama, identifique-se, câmbio.'))),
             N('Liberal, pase al canal siete-dos para tráfico de trabajo, cambio.', 'Liberal, mude para o canal 72 para tráfego de trabalho, câmbio.'),
             Y('Confirme a mudança de canal.',
               O('Recibido, paso al canal siete-dos, fuera.', 'Recebido, passo para o canal 72, fim.', 2, 'Correto e curto, como deve ser no rádio.'),
               O('¿Cuál canal? Repita, cambio.', 'Qual canal? Repita, câmbio.', 1, 'É legítimo pedir repetição, mas o canal tinha sido dito claramente.',
                 ('Repito: canal siete-dos, siete-dos, cambio.', 'Repito: canal 72, 72, câmbio.')),
               O('Okey, chau.', 'Ok, tchau.', 0, 'Nada de "chau" no rádio. Use "Recibido, paso al canal…, fuera."')),
             N('Liberal, Sarandí en canal siete-dos. Vamos a ocupar posición a cinco millas de su proa. Solicito sus intenciones, cambio.',
               'Liberal, Sarandí no canal 72. Vamos ocupar posição a cinco milhas da sua proa. Solicito suas intenções, câmbio.'),
             Y('Informe rumo e velocidade: rumo 180, 12 nós.',
               O('Sarandí, Liberal: mantengo rumo uno-ocho-cero, velocidad uno-dos nudos, cambio.', 'Sarandí, Liberal: mantenho rumo 180, velocidade 12 nós, câmbio.', 2,
                 'Excelente: números algarismo por algarismo, como manda o procedimento.'),
               O('Vamos para el sur, a doce.', 'Vamos para o sul, a doze.', 1, 'Vago. No rádio diga o rumo exato, algarismo por algarismo: "uno-ocho-cero".'),
               O('Rumbo ciento ochenta, velocidad doce nudos, cambio.', 'Rumo cento e oitenta, velocidade doze nós, câmbio.', 1,
                 'Correto, mas no rádio se fala algarismo por algarismo: "uno-ocho-cero", "uno-dos".')),
             N('Recibido. Atención: tengo un pesquero sin AIS a dos millas de su banda de estribor. ¿Cómo me copia?',
               'Recebido. Atenção: tenho um pesqueiro sem AIS a duas milhas do seu boreste. Como me recebe?'),
             Y('Agradeça, diga que vai guinar para bombordo e que entendeu.',
               O('Recibido, gracias. Caigo a babor para aumentar el CPA, cambio.', 'Recebido, obrigado. Guino para bombordo para aumentar o CPA, câmbio.', 2,
                 'Muito bom: reconheceu o aviso e informou a manobra.'),
               O('Gracias, ¿dónde está?', 'Obrigado, onde está?', 1, 'Ele já disse: duas milhas a boreste. Informe sua manobra.',
                 ('Dos millas por su estribor, marcación dos-siete-cero, cambio.', 'Duas milhas a boreste, marcação 270, câmbio.')),
               O('No veo nada.', 'Não vejo nada.', 0, 'Arriscado e pouco profissional. Reconheça e manobre com segurança.')),
             N('Muy bien, Liberal. Gracias por su cooperación. Nos vemos en el ejercicio. Sarandí, fuera.',
               'Muito bem, Liberal. Obrigado pela cooperação. Nos vemos no exercício. Sarandí, fim.'),
         ],
         keys=K(('Lo copio fuerte y claro.', 'Recebo alto e claro.'), ('Pase al canal…', 'Mude para o canal…'),
                ('Solicito sus intenciones.', 'Solicito suas intenções.'), ('rumbo uno-ocho-cero', 'rumo 180 (algarismo por algarismo)'),
                ('Caigo a babor.', 'Guino para bombordo.'), ('Cambio / Fuera', 'Câmbio / Fim'))),

    dict(id='es-cena-uruguay', flag='🇺🇾', country='Uruguai', navy='Armada Nacional del Uruguay',
         partner='Capitán de Corbeta Federico Pereira', role='Segundo Comandante del ROU General Artigas',
         accent='es-UY', level=2, title='Cena en la cámara',
         setting='Montevidéu. A marinha uruguaia oferece um jantar na praça-d\'armas do ROU General Artigas para a delegação brasileira.',
         steps=[
             N('¡Bienvenidos, che! Siéntese acá, a mi derecha. ¿Ya probó el chivito o es su primera vez en Montevideo?',
               'Bem-vindos! Sente-se aqui, à minha direita. Já provou o chivito ou é sua primeira vez em Montevidéu?'),
             Y('Diga que é a primeira vez e que quer provar.',
               O('Es mi primera vez en Montevideo. ¡Me muero por probar el chivito!', 'É minha primeira vez em Montevidéu. Estou louco para provar o chivito!', 2,
                 'Ótimo, simpático e natural.'),
               O('No, nunca.', 'Não, nunca.', 1, 'Correto, mas curto. Demonstre interesse pela comida local.',
                 ('¡Entonces hoy es el día! El chivito es sagrado acá.', 'Então hoje é o dia! O chivito é sagrado aqui.')),
               O('No me gusta la comida de acá.', 'Não gosto da comida daqui.', 0, 'Ofende o anfitrião. Mostre curiosidade, mesmo sem conhecer.',
                 ('Ah… bueno. Capaz que hoy cambia de opinión.', 'Ah… bom. Quem sabe hoje muda de opinião.'))),
             N('¿Y cuánto hace que está en la Marina?', 'E há quanto tempo está na Marinha?'),
             Y('Diga que está na Marinha há doze anos.',
               O('Hace doce años que estoy en la Marina.', 'Estou na Marinha há doze anos.', 2, 'Perfeito: "hace + tempo + que".'),
               O('Estoy en la Marina desde doce años.', 'Estou na Marinha desde doze anos.', 1, '"Desde" é para datas. Para duração use "hace doce años" ou "desde hace doce años".'),
               O('Tengo doce años.', 'Tenho doze anos.', 0, 'Isso quer dizer que você tem 12 anos de idade!',
                 ('¿Doce años? ¡Qué joven para Teniente! (risas)', 'Doze anos? Que jovem para tenente! (risos)'))),
             N('¿Toma mate? Acá en Uruguay andamos con el termo bajo el brazo todo el día.',
               'Toma mate? Aqui no Uruguai andamos com a garrafa térmica debaixo do braço o dia todo.'),
             Y('Aceite e comente que no sul do Brasil também se toma chimarrão.',
               O('¡Sí, claro! En el sur de Brasil también tomamos mate, le decimos chimarrão.', 'Sim, claro! No sul do Brasil também tomamos mate, chamamos de chimarrão.', 2,
                 'Excelente: aceitou e criou uma conexão cultural.'),
               O('Sí, gracias.', 'Sim, obrigado.', 1, 'Educado. Atenção: só diga "gracias" quando não quiser mais mate, pois no Uruguai isso significa "chega".'),
               O('No, eso es de viejos.', 'Não, isso é coisa de velho.', 0, 'Desrespeitoso: o mate é um símbolo nacional uruguaio.',
                 ('¡Uy! Que no te escuche el Comandante…', 'Ui! Que o Comandante não te escute…'))),
             N('¡Bárbaro! Ahora, el Comandante quiere hacer un brindis.', 'Ótimo! Agora o Comandante quer fazer um brinde.'),
             Y('Faça um brinde à amizade entre as marinhas.',
               O('¡Por la amistad entre la Armada uruguaya y la Marina de Brasil! ¡Salud!', 'À amizade entre a Armada uruguaia e a Marinha do Brasil! Saúde!', 2,
                 'Perfeito para a ocasião.'),
               O('¡Salud!', 'Saúde!', 1, 'Funciona, mas num jantar oficial vale dedicar o brinde.'),
               O('¡Arriba, abajo, al centro y adentro!', 'Pra cima, pra baixo, pro centro e pra dentro!', 0,
                 'Brinde de festa, informal demais para a praça-d\'armas.',
                 ('Ja, ja… ese lo dejamos para después de la cena.', 'Ha, ha… esse a gente deixa para depois do jantar.'))),
             N('¡Salud! Fue un placer, Teniente. Ojalá nos visiten más seguido. ¡Ta, nos vemos mañana en el ejercicio!',
               'Saúde! Foi um prazer, Tenente. Tomara que nos visitem mais vezes. Bom, nos vemos amanhã no exercício!'),
         ],
         keys=K(('Hace doce años que estoy en la Marina.', 'Estou na Marinha há doze anos.'),
                ('¿Toma mate?', 'Toma mate?'), ('"Gracias" na roda de mate = não quero mais', '"Obrigado" na roda de mate = chega'),
                ('¡Por la amistad! ¡Salud!', 'À amizade! Saúde!'), ('Ta / Dale', 'Tá / Beleza (Uruguai / Argentina)'))),

    dict(id='es-briefing-atlasur', flag='🇦🇷', country='Argentina', navy='Armada Argentina',
         partner='Capitán de Fragata Lucía Ferraro', role='Oficial de operaciones del ejercicio ATLASUR',
         accent='es-AR', level=2, title='Briefing del ATLASUR',
         setting='Base Naval Puerto Belgrano. Briefing do exercício ATLASUR com Argentina, Brasil, Uruguai e África do Sul.',
         steps=[
             N('Buenos días a todos. Empezamos. Mañana zarpamos a las cero seis cero cero. ¿Alguna pregunta sobre el horario?',
               'Bom dia a todos. Vamos começar. Amanhã suspendemos às 06h00. Alguma pergunta sobre o horário?'),
             Y('Pergunte a que horas é o próximo briefing.',
               O('Sí, Capitán. ¿A qué hora es el próximo briefing?', 'Sim, Capitã. A que horas é o próximo briefing?', 2, 'Claro e respeitoso.'),
               O('¿Cuándo hablamos otra vez?', 'Quando falamos de novo?', 1, 'Entende-se, mas vago. Fale em "briefing" ou "reunión".',
                 ('Mañana a las cero cinco treinta, en esta sala.', 'Amanhã às 05h30, nesta sala.')),
               O('¿Zarpar a las seis? ¡Muy temprano!', 'Suspender às seis? Muito cedo!', 0, 'Reclamar no briefing não pega bem.',
                 ('Es la Marina, Teniente. (risas)', 'É a Marinha, Tenente. (risos)'))),
             N('A las cero cinco treinta. Su fragata va a ser el buque guía de la formación. ¿Está claro?',
               'Às 05h30. Sua fragata vai ser o navio-guia da formatura. Está claro?'),
             Y('Confirme que entendeu.',
               O('Entendido, Capitán. Seremos el buque guía.', 'Entendido, Capitã. Seremos o navio-guia.', 2, 'Perfeito: confirma e repete o essencial.'),
               O('Sí, sí.', 'Sim, sim.', 1, 'Confirmar repetindo o ponto principal evita erros.'),
               O('¿Qué es buque guía?', 'O que é navio-guia?', 1, 'Tudo bem perguntar, mas vale estudar o vocabulário antes.',
                 ('Es el buque que los demás usan de referencia para mantener su puesto.', 'É o navio que os outros usam como referência para manter o posto.'))),
             N('Bien. En la fase dos hay tiro de superficie. ¿Su buque tiene alguna limitación?',
               'Bem. Na fase dois há tiro de superfície. Seu navio tem alguma limitação?'),
             Y('Diga que o radar de direção de tiro está em manutenção até quarta.',
               O('Sí. Nuestro radar de dirección de tiro está en mantenimiento hasta el miércoles.', 'Sim. Nosso radar de direção de tiro está em manutenção até quarta.', 2,
                 'Excelente informação para o planejamento.'),
               O('Tenemos un problema con el radar.', 'Temos um problema com o radar.', 1, 'Seja específico: qual radar e até quando.',
                 ('¿Qué radar y hasta cuándo?', 'Qual radar e até quando?')),
               O('No, todo bien.', 'Não, tudo bem.', 0, 'Esconder uma limitação pode comprometer o exercício e a segurança.')),
             N('Gracias por avisar. Lo reprogramamos para el jueves. ¿Algo más?', 'Obrigado por avisar. Reprogramamos para quinta. Algo mais?'),
             Y('Agradeça e diga que não há mais perguntas.',
               O('Nada más, Capitán. Muchas gracias.', 'Nada mais, Capitã. Muito obrigado.', 2, 'Curto e correto.'),
               O('No, chau.', 'Não, tchau.', 0, '"Chau" é informal demais num briefing.'),
               O('No tengo preguntas.', 'Não tenho perguntas.', 1, 'Correto. Um agradecimento fecha melhor.')),
             N('Perfecto. Nos vemos en el debriefing. ¡Buena navegación a todos!', 'Perfeito. Nos vemos no debriefing. Boa navegação a todos!'),
         ],
         keys=K(('¿A qué hora es el próximo briefing?', 'A que horas é o próximo briefing?'), ('zarpar', 'suspender / sair do porto'),
                ('el buque guía', 'o navio-guia'), ('Está en mantenimiento hasta el miércoles.', 'Está em manutenção até quarta.'),
                ('Nada más. Muchas gracias.', 'Nada mais. Muito obrigado.'))),

    dict(id='es-reabastecimiento-chile', flag='🇨🇱', country='Chile', navy='Armada de Chile',
         partner='Suboficial Mayor Patricio Muñoz', role='Jefe de faena del petrolero AO Almirante Montt',
         accent='es-CL', level=3, title='Reabastecimiento en el mar',
         setting='Exercício UNITAS no Pacífico. Sua fragata vai receber combustível do navio-tanque chileno, navegando lado a lado.',
         steps=[
             N('Fragata brasileña, aquí Almirante Montt. Estamos listos por la banda de babor. Velocidad de faena: uno-dos nudos. ¿Listos para recibir la guía?',
               'Fragata brasileira, aqui Almirante Montt. Estamos prontos pelo bombordo. Velocidade de faina: 12 nós. Prontos para receber a retinida?'),
             Y('Confirme que estão prontos para receber a retinida.',
               O('Afirmativo, listos para recibir la guía por estribor. Personal fuera de la línea de tiro.', 'Afirmativo, prontos para receber a retinida por boreste. Pessoal fora da linha de tiro.', 2,
                 'Muito bom: confirmou o bordo e a segurança do pessoal.'),
               O('Sí, listos.', 'Sim, prontos.', 1, 'Funciona. Informar o bordo e a segurança deixa tudo mais claro.'),
               O('Espere, todavía no sabemos.', 'Espere, ainda não sabemos.', 0, 'Na faina, cada segundo ao lado do navio-tanque é perigoso. Prepare-se antes.',
                 ('Fragata, no podemos esperar mucho acá al costado. ¡Apúrense, oiga!', 'Fragata, não podemos esperar muito aqui ao lado. Andem logo!'))),
             N('¡Guía afuera! Ahora pasamos la manguera de combustible. Avisen cuando esté conectada.',
               'Retinida lançada! Agora passamos o mangote de combustível. Avisem quando estiver conectado.'),
             Y('Avise que o mangote está conectado e que podem começar o bombeio.',
               O('Manguera conectada. Pueden iniciar el bombeo.', 'Mangote conectado. Podem iniciar o bombeio.', 2, 'Claro e na sequência certa.'),
               O('Ya está. Manden el diésel.', 'Pronto. Mandem o diesel.', 1, 'Entende-se, mas use a fraseologia: "manguera conectada, pueden iniciar el bombeo".'),
               O('Creo que está bien conectada.', 'Acho que está bem conectado.', 0, '"Creo" gera dúvida. Confirme antes de autorizar o bombeio.',
                 ('¿Cree o está seguro? Confirme, por favor.', 'Acha ou tem certeza? Confirme, por favor.'))),
             N('Iniciando bombeo. ¡Atención! Tenemos una pérdida en el acople de nuestro lado. Paramos el bombeo.',
               'Iniciando bombeio. Atenção! Temos um vazamento no acoplamento do nosso lado. Paramos o bombeio.'),
             Y('Confirme e informe que vai chamar a equipe de controle de avarias para o convés.',
               O('Recibido, bombeo detenido. Envío a la cubierta el equipo de control de averías por si acaso.', 'Recebido, bombeio parado. Envio ao convés a equipe de controle de avarias por precaução.', 2,
                 'Excelente: reconheceu e tomou uma medida de segurança.'),
               O('¿Qué pasó?', 'O que aconteceu?', 1, 'Ele já explicou. Reconheça e informe o que vai fazer.'),
               O('No importa, sigan bombeando.', 'Não importa, continuem bombeando.', 0, 'Grave falha de segurança: vazamento de combustível é risco de incêndio e poluição.',
                 ('¡Negativo! No bombeamos con una pérdida.', 'Negativo! Não bombeamos com vazamento.'))),
             N('Pérdida controlada. Reiniciamos bombeo. Faltan diez minutos. ¿Todo bien de su lado?',
               'Vazamento controlado. Reiniciamos o bombeio. Faltam dez minutos. Tudo bem do seu lado?'),
             Y('Diga que está tudo certo e agradeça.',
               O('Todo en orden de nuestro lado. Gracias, Almirante Montt, ¡excelente faena!', 'Tudo em ordem do nosso lado. Obrigado, Almirante Montt, excelente faina!', 2, 'Profissional e cordial.'),
               O('Todo bien.', 'Tudo bem.', 1, 'Correto. Um elogio à faina fecha bem.'),
               O('Más o menos.', 'Mais ou menos.', 0, 'Ambíguo numa faina: diga claramente se há problema ou não.')),
             N('¡Bombeo terminado! Desconecten la manguera. ¡Bravo Zulu, fragata! Buena navegación.',
               'Bombeio terminado! Desconectem o mangote. Bravo Zulu, fragata! Boa navegação.'),
         ],
         keys=K(('Listos para recibir la guía.', 'Prontos para receber a retinida.'), ('Manguera conectada.', 'Mangote conectado.'),
                ('Pueden iniciar el bombeo.', 'Podem iniciar o bombeio.'), ('una pérdida', 'um vazamento (Argentina/Chile/Uruguai)'),
                ('¡Bravo Zulu!', 'Muito bem!'))),

    dict(id='es-sar-rio-de-la-plata', flag='🇺🇾', country='Uruguai', navy='Armada Nacional del Uruguay',
         partner='Teniente de Navío Gonzalo Silva', role='Coordinador del MRCC Montevideo',
         accent='es-UY', level=2, title='Búsqueda en el Río de la Plata',
         setting='Um veleiro com três tripulantes está desaparecido no Rio da Prata. O centro de salvamento uruguaio coordena a busca e chama o seu navio.',
         steps=[
             N('Buque brasileño, aquí MRCC Montevideo. Tenemos un velero desaparecido con tres personas a bordo. ¿Pueden apoyar la búsqueda?',
               'Navio brasileiro, aqui é o MRCC Montevidéu. Temos um veleiro desaparecido com três pessoas a bordo. Podem apoiar a busca?'),
             Y('Diga que sim e informe sua posição e hora estimada de chegada.',
               O('Afirmativo. Estamos a veinte millas al este. Podemos estar en la zona en una hora y media.', 'Afirmativo. Estamos a vinte milhas a leste. Podemos estar na área em uma hora e meia.', 2,
                 'Perfeito: aceitou e deu posição e ETA.'),
               O('Sí, podemos.', 'Sim, podemos.', 1, 'Útil, mas o coordenador precisa da posição e do tempo de chegada.',
                 ('Gracias. ¿Su posición y hora estimada de arribo?', 'Obrigado. Sua posição e hora estimada de chegada?')),
               O('No es nuestra zona.', 'Não é a nossa área.', 0, 'No mar, ajudar uma busca é dever. Ofereça apoio.')),
             N('Excelente. Último contacto: hace seis horas, al sur de Punta del Este. Velero blanco, de diez metros, vela roja.',
               'Excelente. Último contato: há seis horas, ao sul de Punta del Este. Veleiro branco, de dez metros, vela vermelha.'),
             Y('Repita os dados para confirmar.',
               O('Copiado: velero blanco de diez metros, vela roja, último contacto al sur de Punta del Este hace seis horas.', 'Copiado: veleiro branco de dez metros, vela vermelha, último contato ao sul de Punta del Este há seis horas.', 2,
                 'Excelente: repetir os dados evita erros na busca.'),
               O('Velero blanco, ok.', 'Veleiro branco, ok.', 1, 'Repita todos os dados importantes.'),
               O('¿De qué color es la vela? Repita.', 'De que cor é a vela? Repita.', 1, 'Tudo bem pedir, mas era "roja" (vermelha).',
                 ('Vela roja, roja.', 'Vela vermelha, vermelha.'))),
             N('Le asigno el sector Bravo. Patrón de búsqueda: cuadrado expansivo. Infórmeme cada media hora.',
               'Designo-lhe o setor Bravo. Padrão de busca: quadrado expansivo. Informe-me a cada meia hora.'),
             Y('Confirme o setor, o padrão e os relatórios.',
               O('Recibido: sector Bravo, cuadrado expansivo, informes cada media hora.', 'Recebido: setor Bravo, quadrado expansivo, relatórios a cada meia hora.', 2, 'Perfeito.'),
               O('Recibido, sector B.', 'Recebido, setor B.', 1, 'Use o alfabeto fonético ("Bravo") e confirme tudo.'),
               O('¿Cuadrado qué?', 'Quadrado o quê?', 0, 'Vale estudar os padrões de busca (SAR) antes do exercício.',
                 ('Cuadrado expansivo, Teniente. Desde el punto de dato, en espiral cuadrada.', 'Quadrado expansivo, Tenente. A partir do ponto datum, em espiral quadrada.'))),
             N('MRCC Montevideo. ¿Alguna novedad?', 'MRCC Montevidéu. Alguma novidade?'),
             Y('Informe que avistou uma balsa salva-vidas laranja com três pessoas.',
               O('¡Afirmativo! Balsa salvavidas naranja con tres personas, en marcación cero-cuatro-cinco, una milla. Arriamos el bote.', 'Afirmativo! Balsa salva-vidas laranja com três pessoas, na marcação 045, uma milha. Arriamos o bote.', 2,
                 'Relatório perfeito: o quê, onde e a ação tomada.'),
               O('¡Encontramos a la gente!', 'Encontramos o pessoal!', 1, 'Boa notícia, mas falta posição e o que vai fazer.',
                 ('¡Excelente! ¿Posición y estado de los náufragos?', 'Excelente! Posição e estado dos náufragos?')),
               O('Hay algo naranja allá.', 'Tem algo laranja lá.', 0, 'Vago demais. Dê marcação, distância e descrição.')),
             N('¡Bravo Zulu! Los tres náufragos están a salvo. Gracias, buque brasileño. MRCC Montevideo, fuera.',
               'Bravo Zulu! Os três náufragos estão a salvo. Obrigado, navio brasileiro. MRCC Montevidéu, fim.'),
         ],
         keys=K(('la búsqueda y rescate', 'a busca e salvamento'), ('el cuadrado expansivo', 'o quadrado expansivo'),
                ('la hora estimada de arribo', 'a hora estimada de chegada (ETA)'), ('los náufragos', 'os náufragos'),
                ('Arriamos el bote.', 'Arriamos o bote.'))),

    dict(id='es-rancho-peru', flag='🇵🇪', country='Peru', navy='Marina de Guerra del Perú',
         partner='Cabo Diego Quispe', role='Cocinero del BAP Guise',
         accent='es-PE', level=1, title='En el comedor',
         setting='Callao. Você almoça no rancho de um navio peruano com a guarnição.',
         steps=[
             N('¡Buenas! Hoy tenemos ceviche y lomo saltado. ¿Qué le sirvo?', 'Olá! Hoje temos ceviche e lomo saltado. O que eu lhe sirvo?'),
             Y('Peça o lomo saltado educadamente.',
               O('Un lomo saltado, por favor. ¡Huele riquísimo!', 'Um lomo saltado, por favor. Está com um cheiro delicioso!', 2, 'Educado e simpático.'),
               O('Lomo.', 'Lomo.', 1, 'Funciona, mas "por favor" faz diferença.'),
               O('Dame eso.', 'Me dá isso.', 0, 'Rude. Use "¿Me sirve…, por favor?".',
                 ('¿Cuál de los dos?', 'Qual dos dois?'))),
             N('¡Aquí tiene! ¿Quiere ají? Pica un poquito.', 'Aqui está! Quer ají (pimenta)? Arde um pouquinho.'),
             Y('Aceite só um pouco.',
               O('Sí, pero solo un poquito, por favor.', 'Sim, mas só um pouquinho, por favor.', 2, 'Perfeito.'),
               O('No, gracias.', 'Não, obrigado.', 1, 'Educado. Provar a comida local agrada o anfitrião.'),
               O('Sí, mucho, mucho.', 'Sim, muito, muito.', 1, 'Corajoso! O ají peruano costuma ser bem forte.',
                 ('¡Ay, cuidado, ah! ¡Este ají es bravo!', 'Ai, cuidado! Este ají é bravo!'))),
             N('¿Y qué tal? ¿Le gusta la comida peruana?', 'E aí? Gosta da comida peruana?'),
             Y('Elogie a comida.',
               O('¡Está buenísimo! Felicitaciones al cocinero.', 'Está ótimo! Parabéns ao cozinheiro.', 2, 'O cozinheiro vai ficar feliz.'),
               O('Está bien.', 'Está bom.', 1, 'Correto, mas pouco entusiasmado.'),
               O('Está exquisito, pero el de Brasil es mejor.', 'Está delicioso, mas o do Brasil é melhor.', 0, 'Comparar e diminuir a comida do anfitrião não pega bem.')),
             N('¡Gracias! Mañana hay causa limeña. ¿Viene?', 'Obrigado! Amanhã tem causa limeña. Vem?'),
             Y('Diga que vem com certeza.',
               O('¡Claro que sí! Mañana vengo seguro.', 'Claro que sim! Amanhã venho com certeza.', 2, 'Ótimo.'),
               O('Tal vez.', 'Talvez.', 1, 'Pouco caloroso.'),
               O('No sé qué es eso.', 'Não sei o que é isso.', 1, 'Honesto! Pergunte: "¿Qué es la causa?".',
                 ('Es puré de papa amarilla con pollo o atún. ¡Le va a encantar!', 'É purê de batata amarela com frango ou atum. Vai adorar!'))),
             N('¡Lo esperamos! Buen provecho, Teniente.', 'Esperamos você! Bom apetite, Tenente.'),
         ],
         keys=K(('¿Qué le sirvo?', 'O que eu lhe sirvo?'), ('Solo un poquito.', 'Só um pouquinho.'),
                ('¡Está buenísimo!', 'Está ótimo!'), ('Buen provecho.', 'Bom apetite.'), ('pica', 'arde (pimenta)'))),

    dict(id='es-curso-espana', flag='🇪🇸', country='Espanha', navy='Armada Española',
         partner='Alférez de Navío Elena Navarro', role='Instructora de la Escuela Naval Militar de Marín',
         accent='es-ES', level=1, title='Primer día de curso',
         setting='Marín, Galícia. Primeiro dia de um curso de intercâmbio na Escola Naval espanhola. Repare no "vosotros" e no "z" com som de "th".',
         steps=[
             N('Buenos días. Usted debe ser el oficial brasileño. ¿Cómo se llama?', 'Bom dia. O senhor deve ser o oficial brasileiro. Como se chama?'),
             Y('Apresente-se.',
               O('Buenos días. Me llamo Rafael Costa, soy Teniente de la Marina de Brasil.', 'Bom dia. Meu nome é Rafael Costa, sou Tenente da Marinha do Brasil.', 2, 'Perfeito.'),
               O('Rafael.', 'Rafael.', 1, 'Correto, mas acrescente posto e marinha.'),
               O('Me llamo es Rafael.', 'Meu chamo é Rafael.', 0, 'Mistura de estruturas: diga "Me llamo Rafael" ou "Mi nombre es Rafael".',
                 ('Encantada, Rafael.', 'Muito prazer, Rafael.'))),
             N('Encantada. Aquí en España, ¿entiende bien nuestro acento?', 'Prazer. Aqui na Espanha, entende bem o nosso sotaque?'),
             Y('Diga que entende quase tudo, mas que às vezes precisa que ela fale mais devagar.',
               O('Entiendo casi todo, pero a veces necesito que hable más despacio.', 'Entendo quase tudo, mas às vezes preciso que fale mais devagar.', 2, 'Excelente frase para qualquer curso.'),
               O('Sí, todo.', 'Sim, tudo.', 1, 'Se não for verdade, você vai se perder. Peça calma quando precisar.'),
               O('No entiendo nada.', 'Não entendo nada.', 0, 'Exagero. Diga o que entende e peça ajuda.',
                 ('¡Pues hablaré más despacio, no se preocupe!', 'Pois falarei mais devagar, não se preocupe!'))),
             N('Muy bien. Vosotros, los alumnos extranjeros, tenéis clase de navegación a las nueve. ¿Tiene alguna duda?',
               'Muito bem. Vocês, os alunos estrangeiros, têm aula de navegação às nove. Tem alguma dúvida?'),
             Y('Pergunte onde é a sala de aula.',
               O('Sí, ¿dónde está el aula de navegación?', 'Sim, onde fica a sala de navegação?', 2, 'Correto. "Aula" é sala de aula.'),
               O('¿Dónde es la clase?', 'Onde é a aula?', 1, 'Para localização use "estar": "¿Dónde está el aula?".'),
               O('¿Puedo llegar a las diez?', 'Posso chegar às dez?', 0, 'Pedir para atrasar no primeiro dia não pega bem.')),
             N('En el edificio de enfrente, segunda planta. ¡Que vaya bien el curso!', 'No prédio em frente, segundo andar. Que o curso corra bem!'),
         ],
         keys=K(('Me llamo…', 'Meu nome é…'), ('Hable más despacio, por favor.', 'Fale mais devagar, por favor.'),
                ('vosotros tenéis', 'vocês têm (só na Espanha)'), ('¿Dónde está el aula?', 'Onde fica a sala?'),
                ('la planta', 'o andar (Espanha; no Cone Sul: "el piso")'))),

    dict(id='es-esmeralda-chile', flag='🇨🇱', country='Chile', navy='Armada de Chile',
         partner='Guardiamarina Ignacio Fuentes', role='Guía a bordo del buque escuela Esmeralda',
         accent='es-CL', level=1, title='Visita a la Esmeralda',
         setting='O navio-escola chileno Esmeralda, um veleiro de quatro mastros, atraca no Rio. Um guarda-marinha mostra o navio.',
         steps=[
             N('¡Hola, bienvenido a la Esmeralda! ¿Sabía que es uno de los veleros más altos del mundo?',
               'Olá, bem-vindo à Esmeralda! Sabia que é um dos veleiros mais altos do mundo?'),
             Y('Diga que não sabia e pergunte a altura dos mastros.',
               O('¡No sabía! ¿Qué altura tienen los palos?', 'Não sabia! Qual a altura dos mastros?', 2, 'Ótimo: em navio, mastro é "palo".'),
               O('¿Es grande?', 'É grande?', 1, 'Pergunta vaga, mas ele vai responder.',
                 ('¡Grandísimo! El palo mayor mide casi cincuenta metros.', 'Enorme! O mastro principal mede quase cinquenta metros.')),
               O('Sí, ya sé todo.', 'Sim, já sei tudo.', 0, 'Corta a conversa. Mostre interesse.')),
             N('Casi cincuenta metros. Los guardiamarinas suben a las vergas para trabajar las velas. ¿Usted subiría?',
               'Quase cinquenta metros. Os guardas-marinha sobem às vergas para trabalhar as velas. O senhor subiria?'),
             Y('Responda com bom humor que tem um pouco de medo de altura.',
               O('¡Me da un poco de miedo la altura, pero lo intentaría!', 'Tenho um pouco de medo de altura, mas tentaria!', 2, 'Simpático e honesto.'),
               O('No.', 'Não.', 1, 'Seco demais.'),
               O('Tengo miedo de altura.', 'Tenho medo de altura.', 1, 'Entende-se, mas o natural é "me da miedo la altura" ou "le tengo miedo a la altura".',
                 ('¡Tranquilo, a todos nos pasa al principio, po!', 'Calma, acontece com todos no começo!'))),
             N('¿Y cuánto tiempo se queda en Valparaíso cuando nos visite?', 'E quanto tempo vai ficar em Valparaíso quando nos visitar?'),
             Y('Diga que ficará uma semana e pergunte o que recomenda.',
               O('Una semana. ¿Qué me recomienda conocer?', 'Uma semana. O que me recomenda conhecer?', 2, 'Ótimo para puxar conversa.'),
               O('Siete días.', 'Sete dias.', 1, 'Responde, mas não continua a conversa.'),
               O('No sé, no me interesa mucho Chile.', 'Não sei, não me interessa muito o Chile.', 0, 'Ofensivo para o anfitrião.')),
             N('¡Los cerros de Valparaíso y una buena empanada de pino! Lo pasará bacán. ¡Gracias por la visita!',
               'Os morros de Valparaíso e uma boa empanada de carne! Vai se divertir muito. Obrigado pela visita!'),
         ],
         keys=K(('el palo', 'o mastro'), ('la verga', 'a verga'), ('Me da miedo la altura.', 'Tenho medo de altura.'),
                ('¿Qué me recomienda?', 'O que me recomenda?'), ('bacán / po', 'legal / reforço de fala (Chile)'))),

    dict(id='es-abordaje-colombia', flag='🇨🇴', country='Colômbia', navy='Armada de Colombia',
         partner='Teniente de Corbeta Andrés Morales', role='Jefe del trozo de visita del ARC 7 de Agosto',
         accent='es-CO', level=3, title='Visita y registro',
         setting='Operação combinada contra o narcotráfico no Caribe. Sua equipe e a colombiana vão abordar uma embarcação suspeita.',
         steps=[
             N('Teniente, el blanco es una lancha rápida sin bandera, a tres millas. Mi equipo aborda primero, el suyo da seguridad. ¿De acuerdo?',
               'Tenente, o alvo é uma lancha rápida sem bandeira, a três milhas. Minha equipe aborda primeiro, a sua dá segurança. De acordo?'),
             Y('Concorde e confirme a função da sua equipe.',
               O('De acuerdo. Mi equipo da seguridad desde el bote y apoya el registro cuando usted lo ordene.', 'De acordo. Minha equipe dá segurança do bote e apoia a revista quando o senhor ordenar.', 2,
                 'Excelente: confirmou a missão e a coordenação.'),
               O('Ok.', 'Ok.', 1, 'Confirme a sua função para evitar mal-entendidos.'),
               O('Mejor abordamos nosotros primero.', 'Melhor nós abordarmos primeiro.', 0, 'O plano já foi definido pelo líder. Discuta antes do briefing, não na hora.',
                 ('Negativo, Teniente. El plan ya está aprobado.', 'Negativo, Tenente. O plano já está aprovado.'))),
             N('La lancha no se detiene. Dé la orden de parar por altavoz, en español y en inglés.',
               'A lancha não para. Dê a ordem de parar pelo alto-falante, em espanhol e em inglês.'),
             Y('Ordene que a lancha pare.',
               O('¡Lancha sin bandera, aquí la Armada! ¡Detenga sus motores inmediatamente!', 'Lancha sem bandeira, aqui é a Marinha! Pare seus motores imediatamente!', 2, 'Firme e claro.'),
               O('Por favor, ¿pueden parar?', 'Por favor, podem parar?', 1, 'Educado demais para a situação. Seja firme e imperativo.'),
               O('¡Paren o disparamos!', 'Parem ou atiramos!', 0, 'Ameaça fora das regras de empeñamiento. Siga a escalada prevista.')),
             N('Se detuvieron. Ya estamos a bordo. Encontramos dos personas y paquetes en la bodega. ¿Qué informa su bote?',
               'Pararam. Já estamos a bordo. Encontramos duas pessoas e pacotes no porão. O que informa o seu bote?'),
             Y('Informe que não há outras embarcações e que o perímetro está seguro.',
               O('Sin otros contactos en la zona. Perímetro seguro.', 'Sem outros contatos na área. Perímetro seguro.', 2, 'Curto e preciso.'),
               O('Todo tranquilo.', 'Tudo tranquilo.', 1, 'Entende-se. Use "perímetro seguro".'),
               O('Creo que vi algo, pero no sé.', 'Acho que vi algo, mas não sei.', 0, 'Se viu algo, informe marcação e distância. Dúvida também se reporta com precisão.',
                 ('¿Marcación y distancia? ¡Confirme!', 'Marcação e distância? Confirme!'))),
             N('Bien. Llevamos la lancha a puerto. Excelente trabajo combinado, Teniente.', 'Bem. Levamos a lancha ao porto. Excelente trabalho combinado, Tenente.'),
             Y('Agradeça e elogie a equipe colombiana.',
               O('Gracias, Teniente. Su equipo trabajó con mucho profesionalismo.', 'Obrigado, Tenente. Sua equipe trabalhou com muito profissionalismo.', 2, 'Perfeito.'),
               O('Gracias.', 'Obrigado.', 1, 'Um elogio fortalece a cooperação.'),
               O('Fue fácil.', 'Foi fácil.', 0, 'Minimiza o trabalho de todos.')),
             N('¡Bravo Zulu para todos! Regresamos al buque.', 'Bravo Zulu para todos! Voltamos ao navio.'),
         ],
         keys=K(('el trozo de visita', 'o grupo de visita e inspeção'), ('¡Detenga sus motores!', 'Pare seus motores!'),
                ('Perímetro seguro.', 'Perímetro seguro.'), ('la bodega', 'o porão'), ('las reglas de empeñamiento', 'as regras de engajamento'))),

    dict(id='es-averias-mexico', flag='🇲🇽', country='México', navy='Armada de México',
         partner='Primer Maestre Rosa Hernández', role='Jefa de control de averías del ARM Benito Juárez',
         accent='es-MX', level=2, title='Ejercicio de averías',
         setting='Exercício de controle de avarias a bordo de uma fragata mexicana. Você faz parte da equipe.',
         steps=[
             N('¡Atención! Ejercicio, ejercicio. Incendio en la cocina. ¿Cuál es su primera acción?',
               'Atenção! Exercício, exercício. Incêndio na cozinha. Qual é a sua primeira ação?'),
             Y('Diga que vai dar o alarme e informar o passadiço.',
               O('Doy la alarma e informo al puente: ¡incendio en la cocina!', 'Dou o alarme e informo o passadiço: incêndio na cozinha!', 2, 'Correto: primeiro alarmar e informar.'),
               O('Busco un extintor.', 'Procuro um extintor.', 1, 'Importante, mas antes dê o alarme.'),
               O('Salgo corriendo.', 'Saio correndo.', 0, 'Nunca abandone sem dar o alarme.',
                 ('¡No! Primero se da la alarma.', 'Não! Primeiro se dá o alarme.'))),
             N('Bien. El humo es denso. ¿Qué equipo necesita?', 'Bem. A fumaça é densa. De que equipamento precisa?'),
             Y('Peça o equipamento de respiração autônoma.',
               O('Necesito un equipo de respiración autónoma, por favor.', 'Preciso de um equipamento de respiração autônoma, por favor.', 2, 'Exato.'),
               O('Una máscara.', 'Uma máscara.', 1, 'Seja preciso: "equipo de respiración autónoma".'),
               O('Nada, entro así.', 'Nada, entro assim.', 0, 'Perigoso! Fumaça densa mata.')),
             N('Fuego controlado. Ahora hay agua en el piso del compartimiento. ¿Qué hacemos?', 'Fogo controlado. Agora há água no piso do compartimento. O que fazemos?'),
             Y('Sugira ligar a bomba de esgoto.',
               O('Hay que arrancar la bomba de achique.', 'É preciso ligar a bomba de esgoto.', 2, '"Achicar" é tirar água: termo correto.'),
               O('Secamos con trapos.', 'Secamos com panos.', 1, 'Não dá conta de muita água.'),
               O('Lo dejamos así.', 'Deixamos assim.', 0, 'Água acumulada afeta a estabilidade.')),
             N('¡Excelente! Fin del ejercicio. ¡Bien hecho, equipo!', 'Excelente! Fim do exercício. Muito bem, equipe!'),
         ],
         keys=K(('¡Incendio en la cocina!', 'Incêndio na cozinha!'), ('el equipo de respiración autónoma', 'o equipamento de respiração autônoma'),
                ('la bomba de achique', 'a bomba de esgoto (tirar água)'), ('Ejercicio, ejercicio.', 'Exercício, exercício.'),
                ('Fin del ejercicio.', 'Fim do exercício.'))),

    dict(id='es-anfibio-argentina', flag='🇦🇷', country='Argentina', navy='Armada Argentina',
         partner='Sargento Primero Hernán Acosta', role='Infante de marina del Batallón de Infantería de Marina Nº 2',
         accent='es-AR', level=2, title='Desembarco en Puerto Belgrano',
         setting='Exercício anfíbio com a Infantería de Marina argentina. Você coordena a chegada dos fuzileiros brasileiros na praia.',
         steps=[
             N('¿Qué tal, Teniente? Las lanchas llegan a la playa a la hora H. ¿Cuántos infantes trae?',
               'E aí, Tenente? As lanchas chegam à praia na hora H. Quantos fuzileiros traz?'),
             Y('Diga que traz um pelotão de trinta fuzileiros.',
               O('Traigo una sección de treinta infantes de marina.', 'Trago um pelotão de trinta fuzileiros.', 2, 'Na Argentina, o pelotão costuma se chamar "sección".'),
               O('Treinta.', 'Trinta.', 1, 'Correto, mas sem contexto.'),
               O('Muchos.', 'Muitos.', 0, 'Vago demais para planejar.',
                 ('¿Muchos cuántos? Necesito el número exacto, che.', 'Muitos quantos? Preciso do número exato.'))),
             N('Bárbaro. El punto de reunión es detrás de las dunas. ¿Lo ve en la carta?', 'Ótimo. O ponto de reunião é atrás das dunas. Vê na carta?'),
             Y('Confirme que viu o ponto de reunião.',
               O('Sí, lo veo. Nos reunimos detrás de las dunas después del desembarco.', 'Sim, estou vendo. Nos reunimos atrás das dunas depois do desembarque.', 2, 'Confirmou repetindo o ponto.'),
               O('Sí.', 'Sim.', 1, 'Confirmar com detalhes evita erros.'),
               O('No tengo carta.', 'Não tenho carta.', 0, 'Chegar sem carta no exercício… peça uma cópia antes!',
                 ('Tome, acá tiene una copia.', 'Tome, aqui tem uma cópia.'))),
             N('Después aseguramos el perímetro y avanzamos al objetivo: la colina. ¿Alguna pregunta?',
               'Depois garantimos o perímetro e avançamos para o objetivo: a colina. Alguma pergunta?'),
             Y('Pergunte qual é a frequência de rádio da companhia.',
               O('Sí, ¿cuál es la frecuencia de radio de la compañía?', 'Sim, qual é a frequência de rádio da companhia?', 2, 'Pergunta essencial.'),
               O('¿Vamos a caminar mucho?', 'Vamos andar muito?', 1, 'Válida, mas há perguntas mais importantes.'),
               O('No, todo claro.', 'Não, tudo claro.', 1, 'Tudo bem, mas confirme as comunicações.')),
             N('Canal tres. ¡Adsumus, como dicen ustedes! Nos vemos en la playa.', 'Canal três. Adsumus, como vocês dizem! Nos vemos na praia.'),
         ],
         keys=K(('la sección', 'o pelotão (Argentina)'), ('el punto de reunión', 'o ponto de reunião'),
                ('asegurar el perímetro', 'garantir o perímetro'), ('la hora H', 'a hora H'), ('¡Bárbaro!', 'Ótimo! (Argentina/Uruguai)'))),
]


def main():
    cats = vocab()
    for x in EXCHANGES:
        for st in x['steps']:
            if st['who'] == 'you':
                assert any(o['score'] == 2 for o in st['options']), x['id']
    out = {'version': 1, 'perDay': 10, 'categories': cats, 'exchanges': EXCHANGES}
    os.makedirs(os.path.join(ROOT, 'data/es'), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'data/es/navy.json'), 'w'), ensure_ascii=False, indent=1)
    print(sum(len(c['words']) for c in cats), 'termos,', len(EXCHANGES), 'intercâmbios')


if __name__ == '__main__':
    main()
