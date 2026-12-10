# Aventura no Chile — história ramificada em espanhol chileno.
# Gera data/es/trips/es-chile.json.  Rodar:  python3 tools/es/story_chile.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import story_dsl
from story_dsl import *

story_dsl.ORDER = ["es-argentina", "es-uruguay", "es-chile"]
ch = []

# ---------------------------------------------------------------- 1
ch.append(chapter("c1", "🛂", "Aduana do SAG", "Aduana y SAG",
  {"sky": "day", "items": [["✈️", "fly"], ["🏔️", "bob"], ["🐶", "walk"]]},
  {
  "start": [
    N("¡Hola, {name}! O Kiko 🎓🦜 chegou a Santiago do Chile, com a Cordilheira dos Andes logo ali! O chileno fala rápido, \"come\" o s final e usa muitas gírias. Mas calma, a gente aprende!"),
    TIP("🍎", "O SAG é rigoroso!", "No Chile, o SAG (Serviço Agrícola) controla a entrada de alimentos. É obrigatório declarar frutas, carnes, queijos, mel e sementes no formulário. Não declarar dá multa alta!",
        dos=["Marcar \"sí\" no formulário se tiver qualquer comida", "Jogar frutas no lixo antes da fila"], donts=["Esconder comida na mala", "Achar que um sanduíche \"não conta\""]),
    T("Inspector SAG", "Buenas tardes. ¿Trae frutas, carnes, quesos o semillas?", "Boa tarde. Traz frutas, carnes, queijos ou sementes?"),
    N("Na bolsa da criança tem uma maçã do avião… 🍎"),
    C("O que você responde?", [
        O("Sí, tenemos una manzana. La declaramos.", "good", "Perfeito! Declarar nunca dá problema.", go="declara", pt="Sim, temos uma maçã. Estamos declarando."),
        O("No, nada.", "bad", "Hmm… o cachorro do SAG tem outra opinião. 🐶", go="perro", pt="Não, nada."),
    ]),
  ],
  "declara": [
    T("Inspector SAG", "Gracias por declarar. La manzana se queda acá. Pueden pasar.", "Obrigado por declarar. A maçã fica aqui. Podem passar."),
    B("Obrigado. Tenha um bom dia.", "Gracias. Que tenga un buen día.", ["tengo", "noche"]),
    GO("taxi"),
  ],
  "perro": [
    N("Um labrador do SAG senta ao lado da mochila. A maçã foi encontrada! 😬", "oops"),
    T("Inspector SAG", "Usted dijo que no traía frutas. Esto es una infracción.", "O senhor disse que não trazia frutas. Isto é uma infração."),
    Y("Perdón, me olvidé. Fue sin querer.", "Desculpe, eu esqueci. Foi sem querer."),
    T("Inspector SAG", "Esta vez es una advertencia. La próxima, multa.", "Desta vez é uma advertência. Na próxima, multa."),
    GO("taxi"),
  ],
  "taxi": [
    N("Na saída, vocês procuram transporte até o hotel em Providencia."),
    G("Você", "you", "¿Dónde ___ los taxis oficiales?", "están", ["están", "son", "hay", "tienen"], "Onde ficam os táxis oficiais?"),
    T("Funcionario", "Allá, al fondo a la derecha. ¡Bienvenidos a Chile!", "Ali, no fundo à direita. Bem-vindos ao Chile!"),
    END("chegada", "Final: bem-vindos ao Chile", "Os Andes nevados aparecem pela janela do táxi. 🏔️🇨🇱"),
  ],
  }, "SAG, declarar comida e o cachorro farejador."))

# ---------------------------------------------------------------- 2
ch.append(chapter("c2", "🚇", "Metrô e chilenismos", "Metro y chilenismos",
  {"sky": "day", "items": [["🚇", "drive"], ["💬", "pulse"], ["🏙️", "sway"]]},
  {
  "start": [
    N("O metrô de Santiago é moderno e rápido. Para andar, precisa do cartão \"bip!\"."),
    T("Cajera", "Hola, ¿qué necesita?", "Olá, do que precisa?"),
    C("Peça o cartão:", [
        O("Hola, quiero comprar dos tarjetas bip y cargarlas, por favor.", "good", "Perfeito!", pt="Olá, quero comprar dois cartões bip e carregá-los, por favor."),
        O("Un ticket.", "ok", "Ela entende, mas o cartão bip! é o que você precisa.", pt="Um bilhete."),
    ]),
    T("Cajera", "Ya, ¿cuánto le cargo?", "Tá, quanto eu carrego?"),
    EX("Ya", "No Chile, \"ya\" serve para quase tudo: \"tá bom\", \"ok\", \"pronto\". \"¡Ya po!\" = \"tá bom, ué!\".", [("Ya, gracias.", "Tá, obrigado."), ("¡Ya po!", "Tá bom, ué!")]),
    G("Você", "you", "___ mil pesos en cada una.", "Cinco", ["Cinco", "Cien", "Quince", "Cero"], "Cinco mil pesos em cada um."),
    N("No vagão, um jovem chileno puxa conversa."),
    T("Matías", "¿Cachai el metro? Si vai a Bellavista, bájate en Baquedano, po.", "Entende o metrô? Se você vai para Bellavista, desce em Baquedano, ué."),
    TIP("🇨🇱", "Chilenismos", "\"¿Cachai?\" = entendeu?; \"po\" = reforço no fim da frase (de \"pues\"); \"bacán\" = legal; \"al tiro\" = já, na hora; \"luca\" = mil pesos (como na Argentina).",
        dos=["Pedir \"¿Puede hablar más lento?\" se não entender"], donts=["Fingir que entendeu"]),
    C("Você não entendeu nada:", [
        O("Perdón, no cacho. ¿Puedes hablar más lento?", "good", "Genial! Usou o \"cachar\" chileno e pediu calma.", go="lento", pt="Desculpe, não entendi. Pode falar mais devagar?"),
        O("Sim com a cabeça e sorrir", "bad", "Ih… e agora, onde desce?", go="perdido", lang="pt"),
    ]),
  ],
  "lento": [
    T("Matías", "(risas) ¡Bacán! Dije: para ir a Bellavista, bájate en la estación Baquedano.", "(risos) Legal! Eu disse: para ir a Bellavista, desce na estação Baquedano."),
    Y("¡Ah, ya! Gracias, muy amable.", "Ah, tá! Obrigado, muito gentil."),
    END("bellavista", "Final: chegou a Bellavista", "Bairro boêmio com casas coloridas e a casa do Neruda! 🎨"),
  ],
  "perdido": [
    N("Vocês passaram de Baquedano e foram parar no fim da linha! 😅", "oops"),
    B("Com licença, como volto para Baquedano?", "Disculpe, ¿cómo vuelvo a Baquedano?", ["voy", "donde"]),
    END("perdido", "Final: fim da linha", "Volta mais longa, mas aprenderam: \"no cacho\" = não entendi!"),
  ],
  }, "Cartão bip!, \"ya\", \"¿cachai?\", \"po\" e \"bacán\"."))

# ---------------------------------------------------------------- 3
ch.append(chapter("c3", "🌭", "Completo e once", "Completo y once",
  {"sky": "dusk", "items": [["🌭", "bob"], ["🥑", "float"], ["☕", "pulse"]]},
  {
  "start": [
    N("Fome! No Chile, o lanche mais popular é o \"completo\": um cachorro-quente gigante com abacate, tomate e maionese. O \"completo italiano\" tem as cores da bandeira da Itália!"),
    T("Cajero", "¿Qué se va a servir?", "O que vai querer?"),
    EX("Palta", "Abacate no Chile, Argentina e Uruguai é \"palta\". No México e na Espanha é \"aguacate\". E o chileno coloca palta em tudo!", [("Con harta palta, por favor.", "Com bastante abacate, por favor.")]),
    C("Faça o pedido:", [
        O("Dos completos italianos y dos sin palta para los niños, por favor.", "good", "Perfeito, até pensou nas crianças!", pt="Dois completos italianos e dois sem abacate para as crianças, por favor."),
        O("Cuatro hot dogs.", "ok", "Ele entende, mas aqui é \"completo\"!", pt="Quatro cachorros-quentes."),
    ]),
    T("Cajero", "¿Para servir o para llevar?", "Para comer aqui ou para viagem?"),
    G("Você", "you", "Para ___, gracias.", "servir", ["servir", "salir", "sentir", "subir"], "Para comer aqui, obrigado."),
    N("À tarde, a família chilena do apartamento ao lado convida vocês para \"tomar once\"."),
    TIP("☕", "Tomar once", "\"Once\" é o lanche da tarde/noite chileno, entre 18h e 20h: pão marraqueta, palta, queijo, presunto, chá ou café. Muitas famílias fazem once em vez de jantar.",
        dos=["Aceitar o convite", "Elogiar o pão marraqueta"], donts=["Chegar com fome de jantar completo"]),
    T("Señora Carmen", "¿Van a tomar once con nosotros? Hay marraqueta recién hecha.", "Vão tomar once com a gente? Tem marraqueta fresquinha."),
    C("Responda:", [
        O("¡Con mucho gusto! ¿Llevamos algo?", "good", "Educadíssimo! Oferecer levar algo é sempre bem-visto.", go="once", pt="Com muito prazer! Levamos alguma coisa?"),
        O("¿Once? Pero son las siete…", "ok", "Hehe, não é a hora! \"Once\" é o nome do lanche.", go="hora", pt="Once? Mas são sete horas…"),
    ]),
  ],
  "hora": [
    T("Señora Carmen", "(risas) No, \"once\" es la merienda, no la hora. ¡Vengan!", "(risos) Não, \"once\" é o lanche, não a hora. Venham!"),
    GO("once"),
  ],
  "once": [
    T("Señora Carmen", "¿Té o café? ¿Le pongo palta al pan?", "Chá ou café? Coloco abacate no pão?"),
    B("Um chá, por favor. E sim, com abacate!", "Un té, por favor. ¡Y sí, con palta!", ["café", "aguacate"]),
    END("once", "Final: once em família", "Marraqueta, palta e conversa boa. ¡Qué rico! ☕🥑"),
  ],
  }, "Completo italiano, palta e a once chilena."))

# ---------------------------------------------------------------- 4
ch.append(chapter("c4", "🏔️", "Neve nos Andes", "Nieve en los Andes",
  {"sky": "day", "items": [["🏔️", "bob"], ["⛷️", "drive"], ["❄️", "spin"]]},
  {
  "start": [
    N("Passeio para a neve! A estrada até Farellones tem 40 curvas. Lá em cima, vocês precisam alugar roupa."),
    T("Encargado", "Hola, ¿qué necesitan arrendar?", "Olá, o que precisam alugar?"),
    EX("Arrendar", "No Chile, alugar é \"arrendar\". Na Argentina e no Uruguai, \"alquilar\". Os dois são entendidos em todo lugar.", [("Quiero arrendar un auto.", "Quero alugar um carro.")]),
    C("Peça a roupa:", [
        O("Necesitamos parkas, pantalones de nieve y botas para cuatro.", "good", "Perfeito! \"Parka\" é o casaco de neve.", pt="Precisamos de jaquetas, calças de neve e botas para quatro."),
        O("Ropa de frío, mucha.", "ok", "Ele entende, mas vai perguntar tudo de novo.", pt="Roupa de frio, muita."),
    ]),
    T("Encargado", "¿Qué número calzan?", "Que número vocês calçam?"),
    G("Você", "you", "Yo ___ cuarenta y dos.", "calzo", ["calzo", "como", "cuesta", "cargo"], "Eu calço quarenta e dois."),
    T("Encargado", "¿Y van a tomar clases de esquí o solo a jugar en la nieve?", "E vão fazer aula de esqui ou só brincar na neve?"),
    C("Escolha:", [
        O("Queremos una clase de esquí para principiantes.", "good", "Corajosos! Vamos lá.", go="esqui", pt="Queremos uma aula de esqui para iniciantes."),
        O("Solo jugar en la nieve y hacer un mono de nieve.", "good", "Divertido e seguro! \"Mono de nieve\" = boneco de neve.", go="boneco", pt="Só brincar na neve e fazer um boneco de neve."),
    ]),
  ],
  "esqui": [
    T("Instructora", "Rodillas flexionadas… ¡y frenen haciendo cuña! ¡Eso!", "Joelhos flexionados… e freiem fazendo cunha! Isso!"),
    N("Você cai três vezes, mas na quarta desce a pista inteira! ⛷️"),
    Y("¡Lo logré! ¡Qué bacán!", "Consegui! Que legal!"),
    END("esqui", "Final: esquiador iniciante", "Desceu a pista dos Andes! ⛷️🏔️"),
  ],
  "boneco": [
    N("As crianças fazem um boneco de neve com um gorro chileno. ⛄"),
    B("Que frio! Vamos tomar um chocolate quente.", "¡Qué frío! Vamos a tomar un chocolate caliente.", ["calor", "frío"]),
    END("boneco", "Final: boneco de neve", "Primeira neve das crianças, que lembrança! ⛄❄️"),
  ],
  }, "Arrendar, parka, calçar e neve nos Andes."))

# ---------------------------------------------------------------- 5
ch.append(chapter("c5", "🎨", "Valparaíso", "Valparaíso",
  {"sky": "day", "items": [["🎨", "bob"], ["🚡", "float"], ["⚓", "sway"]]},
  {
  "start": [
    N("Valparaíso: um porto cheio de morros (\"cerros\"), casas coloridas e grafites. Para subir os morros há os antigos \"ascensores\" (funiculares)."),
    T("Boletero", "¿Suben al Cerro Alegre? Son cien pesos por persona.", "Vão subir ao Cerro Alegre? São cem pesos por pessoa."),
    C("Responda:", [
        O("Sí, cuatro boletos, por favor.", "good", "Perfeito!", pt="Sim, quatro bilhetes, por favor."),
        O("¿Cuatro? ¿Es seguro? Parece muy viejo.", "ok", "Hehe, é antigo mas funciona há mais de cem anos!", pt="Quatro? É seguro? Parece muito velho."),
    ]),
    TIP("📱", "Atenção com o celular", "Em lugares turísticos e cheios, como o centro de Valparaíso, guarde bem o celular e a carteira. Use a mochila na frente.",
        dos=["Mochila na frente", "Tirar foto e guardar o celular"], donts=["Deixar o celular na mesa do bar", "Andar à noite em ruas vazias"]),
    N("No Cerro Alegre, uma artista vende quadros de Valparaíso."),
    T("Artista", "¿Le gusta? Lo pinté yo. Es la vista desde el Paseo Atkinson.", "Gostou? Eu que pintei. É a vista do Passeio Atkinson."),
    G("Você", "you", "¡Es precioso! ¿Cuánto ___?", "vale", ["vale", "pesa", "mide", "dura"], "É lindo! Quanto custa?"),
    T("Artista", "Quince lucas.", "Quinze mil."),
    C("O que você faz?", [
        O("Me lo llevo. ¿Me lo puede envolver bien para el avión?", "good", "Ótimo, já pensando na viagem!", go="compra", pt="Vou levar. Pode embrulhar bem para o avião?"),
        O("Está muy caro, gracias.", "ok", "Tudo bem recusar com educação.", go="mirador", pt="Está muito caro, obrigado."),
    ]),
  ],
  "compra": [
    T("Artista", "¡Al tiro! Con harto papel para que no se dañe.", "Na hora! Com bastante papel para não estragar."),
    EX("Al tiro", "\"Al tiro\" é uma expressão chilena que quer dizer \"agora mesmo, na hora\". \"Harto\" = muito, bastante.", [("Vengo al tiro.", "Já volto."), ("Hace harto frío.", "Está fazendo muito frio.")]),
    GO("mirador"),
  ],
  "mirador": [
    N("No mirante, o pôr do sol pinta o porto de laranja. 🌅"),
    B("Que vista linda! Tira uma foto nossa?", "¡Qué vista más linda! ¿Nos saca una foto?", ["toma", "fea"]),
    END("valpo", "Final: pôr do sol em Valpo", "Os chilenos chamam a cidade de \"Valpo\". Inesquecível! 🌅🎨"),
  ],
  }, "Cerros, ascensores, \"al tiro\", \"harto\" e cuidado com o celular."))

# ---------------------------------------------------------------- 6
ch.append(chapter("c6", "🍷", "Vinícola e despedida", "Viña y despedida",
  {"sky": "dusk", "items": [["🍇", "bob"], ["🍷", "sway"], ["🛫", "fly"]]},
  {
  "start": [
    N("Último passeio: uma vinícola (\"viña\") no Vale do Maipo, perto de Santiago. O Chile é famoso pelo vinho carménère."),
    T("Guía", "Bienvenidos a la viña. ¿Los niños quieren jugo de uva mientras los adultos prueban vino?", "Bem-vindos à vinícola. As crianças querem suco de uva enquanto os adultos provam vinho?"),
    C("Responda:", [
        O("¡Sí, perfecto! Gracias por pensar en los niños.", "good", "Simpático e educado!", pt="Sim, perfeito! Obrigado por pensar nas crianças."),
        O("No, ellos también toman vino.", "bad", "Nãooo! Crianças não bebem vinho. 😅", go="nao", pt="Não, eles também bebem vinho."),
    ]),
    GO("prova"),
  ],
  "nao": [
    T("Guía", "(risas) ¡Imposible! Los niños, jugo de uva.", "(risos) Impossível! Crianças, suco de uva."),
    Y("¡Era una broma! Jugo para ellos, claro.", "Era brincadeira! Suco para eles, claro."),
    GO("prova"),
  ],
  "prova": [
    T("Guía", "Este es un carménère. ¿Qué le parece?", "Este é um carménère. O que acha?"),
    G("Você", "you", "Es muy suave. Me ___ mucho.", "gusta", ["gusta", "gusto", "gustan", "gustas"], "É muito suave. Gosto muito."),
    EX("Gustar", "\"Me gusta\" funciona ao contrário do português: a coisa é o sujeito. \"Me gusta el vino\" (singular), \"me gustan los vinos\" (plural).", [("Me gusta el carménère.", "Gosto do carménère."), ("Me gustan las empanadas.", "Gosto das empanadas.")]),
    N("No dia seguinte, no aeroporto, a señora Carmen e o Matías vêm se despedir com um abraço."),
    T("Matías", "¿Y? ¿Les gustó Chile, po?", "E aí? Gostaram do Chile?"),
    C("Responda:", [
        O("¡Nos encantó! Chile es bacán. ¡Vamos a volver al tiro!", "good", "Hahaha, usou dois chilenismos! Os chilenos vão adorar.", pt="Adoramos! O Chile é demais. Vamos voltar logo!"),
        O("Sí, gracias.", "ok", "Correto, mas pouco caloroso para a despedida.", pt="Sim, obrigado."),
    ]),
    B("Muito obrigado por tudo. Até logo!", "Muchas gracias por todo. ¡Hasta luego!", ["nada", "pronto"]),
    END("volta", "Final: hasta luego, Chile", "Parabéns! Vocês completaram a Aventura no Chile. 🇨🇱✈️🇧🇷 Repita os capítulos para descobrir outros caminhos!"),
  ],
  }, "Viña, carménère, \"me gusta\" e despedida com chilenismos."))

ISLANDS = {'c1': ['🛂', '🍎'], 'c2': ['🚇', '💬'], 'c3': ['🌭', '☕'], 'c4': ['🏔️', '⛷️'], 'c5': ['🎨', '🚡'], 'c6': ['🍷', '🇧🇷']}
for c in ch:
    c["island"] = ISLANDS[c["id"]]

trip = {
  "id": "es-chile",
  "title": "Aventura no Chile",
  "titleEn": "Aventura en Chile",
  "emoji": "🇨🇱",
  "intro": "SAG na chegada, metrô e chilenismos, completo e once, neve nos Andes, Valparaíso e vinícola. Com \"¿cachai?\", \"po\", \"bacán\" e \"al tiro\".",
  "chapters": ch,
  "theme": "andes",
  "route": "🛫 São Paulo → Santiago",
  "boss": {"name": "O Condor dos Andes", "emoji": "🦅", "intro": "O Condor dos Andes guarda a cordilheira e só deixa passar quem fala espanhol de verdade. ¿Cachai?"},
}
root = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'es', 'trips')
os.makedirs(root, exist_ok=True)
save_trip(trip, root)
for c in ch:
    print(c["id"], len(c["nodes"]), "nós,", len(c["endings"]), "finais")
