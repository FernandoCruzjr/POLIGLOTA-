# Aventura em Buenos Aires (Argentina) — história ramificada em espanhol rioplatense.
# Gera data/es/trips/es-argentina.json.  Rodar:  python3 tools/es/story_argentina.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import story_dsl
from story_dsl import *

story_dsl.ORDER = ["es-argentina", "es-uruguay", "es-chile"]
ch = []

# ---------------------------------------------------------------- 1
ch.append(chapter("c1", "🛂", "Chegada em Ezeiza", "Llegada a Ezeiza",
  {"sky": "day", "items": [["✈️", "fly"], ["🇦🇷", "wave"], ["🛂", "pulse"]]},
  {
  "start": [
    N("¡Hola, {name}! Aqui é o Professor Kiko 🎓🦜, agora falando espanhol! Vocês acabaram de pousar no aeroporto de Ezeiza, em Buenos Aires. O espanhol daqui é o rioplatense: \"vos\" em vez de \"tú\", e o \"ll\" e o \"y\" soam como \"ch\" chiado. \"Calle\" vira \"cashe\"!"),
    TIP("🇦🇷", "Brasileiro na Argentina", "Brasileiros entram na Argentina só com o RG (carteira de identidade) ou passaporte, sem visto. O documento precisa estar em bom estado e ter menos de 10 anos.",
        dos=["Levar RG em bom estado ou passaporte", "Ter o endereço do hotel à mão", "Cumprimentar com \"buen día\""],
        donts=["Levar CNH como documento de viagem", "Fazer piadas na fila da migração"]),
    T("Oficial", "Buen día. Documento, por favor. ¿Motivo del viaje?", "Bom dia. Documento, por favor. Motivo da viagem?"),
    C("Como você responde?", [
        O("Buen día. Venimos de vacaciones, por una semana.", "good", "Perfeito: cumprimento, motivo e tempo. Curto e claro.", pt="Bom dia. Viemos de férias, por uma semana."),
        O("Turismo.", "ok", "Funciona! Mas um \"buen día\" antes deixa tudo mais simpático.", pt="Turismo."),
        O("Vengo a trabajar un poquito y pasear.", "bad", "Cuidado! \"Trabajar\" faz o oficial pensar em trabalho sem visto. Veja…", go="trabajo", pt="Venho trabalhar um pouquinho e passear."),
    ]),
    GO("hotel"),
  ],
  "trabajo": [
    T("Oficial", "¿Trabajar? ¿Tiene permiso de trabajo?", "Trabalhar? Tem permissão de trabalho?"),
    Y("No, no. Perdón, me expresé mal. Venimos solo de vacaciones.", "Não, não. Desculpe, eu me expressei mal. Viemos só de férias."),
    T("Oficial", "Ah, bueno. Tenga cuidado con lo que dice acá. Siga.", "Ah, tá. Tenha cuidado com o que diz aqui. Pode seguir."),
    GO("hotel"),
  ],
  "hotel": [
    T("Oficial", "¿Dónde se van a alojar?", "Onde vão se hospedar?"),
    G("Você", "you", "En un ___ en Palermo.", "hotel", ["hotel", "hospital", "colectivo", "boliche"], "Num hotel em Palermo."),
    T("Oficial", "Perfecto. Bienvenidos a la Argentina.", "Perfeito. Bem-vindos à Argentina."),
    N("Na saída, dezenas de pessoas oferecem \"¡Taxi, taxi!\". O Kiko avisa: o mais seguro é o táxi oficial do balcão ou um \"remís\" (carro com motorista, preço combinado antes)."),
    EX("Remís", "Na Argentina, \"remís\" é um carro com motorista e preço fechado antes da corrida. No aeroporto há balcões oficiais.", [("¿Cuánto sale hasta Palermo?", "Quanto custa até Palermo?"), ("¿Me lleva a esta dirección?", "Me leva para este endereço?")]),
    C("Escolha o transporte:", [
        O("Quiero un remís a Palermo. ¿Cuánto sale?", "good", "Ótimo! No balcão oficial, preço fechado. \"¿Cuánto sale?\" é bem argentino.", go="remis", pt="Quero um remís para Palermo. Quanto custa?"),
        O("Aceitar o primeiro desconhecido que oferece táxi", "bad", "Hmm… vamos ver no que dá.", go="trucho", pt=None, lang="pt"),
    ]),
  ],
  "remis": [
    T("Atendente", "Sale cuarenta mil pesos. ¿Paga en efectivo o con tarjeta?", "Custa quarenta mil pesos. Paga em dinheiro ou com cartão?"),
    B("Com cartão, por favor.", "Con tarjeta, por favor.", ["efectivo", "plata"]),
    END("remis", "Final: remís seguro", "Viagem tranquila até Palermo. ¡Bienvenidos a Buenos Aires! 🚗🇦🇷"),
  ],
  "trucho": [
    N("O motorista não tem identificação e, no meio do caminho, diz que o preço \"es en dólares\". 😬", "oops"),
    T("Chofer", "Son cien dólares, amigo.", "São cem dólares, amigo."),
    Y("¡No! Habíamos dicho pesos. Pare acá, por favor.", "Não! Tínhamos combinado pesos. Pare aqui, por favor."),
    EX("Trucho", "\"Trucho\" é a gíria argentina para falso, pirata. \"Un taxi trucho\" é um táxi clandestino. Fuja deles!", [("Ese taxi es trucho.", "Esse táxi é clandestino.")]),
    END("trucho", "Final: táxi trucho", "Vocês desceram e pegaram um táxi oficial. Lição: no aeroporto, só balcão oficial! 🚕"),
  ],
  }, "Migração, \"buen día\", remís e táxi trucho."))

# ---------------------------------------------------------------- 2
ch.append(chapter("c2", "💵", "Dinheiro e câmbio", "Plata y cambio",
  {"sky": "day", "items": [["💵", "float"], ["🏦", "pulse"], ["💳", "spin"]]},
  {
  "start": [
    N("Em Buenos Aires, dinheiro se chama \"plata\" e mil pesos é \"una luca\". O Kiko explica que muita coisa se paga com cartão, mas efetivo ainda ajuda em feiras e táxis."),
    TIP("💵", "Câmbio na Argentina", "Os preços na Argentina mudam rápido. Compare: cartão de crédito estrangeiro costuma usar uma cotação boa; casas de câmbio oficiais também. Nunca troque dinheiro com quem aborda você na rua (os \"arbolitos\" da Calle Florida).",
        dos=["Trocar em casa de câmbio oficial", "Perguntar se aceitam cartão", "Conferir o troco"],
        donts=["Trocar com desconhecidos na rua", "Andar com muita plata no bolso"]),
    T("Cajero", "Hola, ¿qué necesitás?", "Oi, do que você precisa?"),
    EX("Vos", "Na Argentina e no Uruguai se usa \"vos\" em vez de \"tú\": \"¿qué necesitás?\", \"¿de dónde sos?\", \"vos tenés\". Com desconhecidos mais velhos ou em situação formal, use \"usted\".", [("¿De dónde sos?", "De onde você é?"), ("Vos tenés razón.", "Você tem razão.")]),
    C("Você quer trocar 100 dólares:", [
        O("Quiero cambiar cien dólares a pesos, por favor.", "good", "Perfeito e educado!", pt="Quero trocar cem dólares por pesos, por favor."),
        O("Dame pesos.", "ok", "Ele entende, mas \"por favor\" faz falta.", pt="Me dá pesos."),
    ]),
    T("Cajero", "Dale. Acá tenés: ciento veinte lucas.", "Beleza. Aqui está: cento e vinte mil."),
    G("Você", "you", "¿Me lo podés dar en billetes más ___?", "chicos", ["chicos", "grandes", "caros", "lindos"], "Pode me dar em notas menores?"),
    T("Cajero", "Sí, obvio.", "Sim, claro."),
    N("Depois, numa loja de lembranças em Florida, a vendedora pergunta como você vai pagar."),
    T("Vendedora", "Son quince lucas. ¿Efectivo o tarjeta?", "São quinze mil. Dinheiro ou cartão?"),
    C("O que você faz?", [
        O("¿Hay descuento en efectivo?", "good", "Esperto! Muitas lojas dão desconto pagando em efetivo.", go="desc", pt="Tem desconto em dinheiro?"),
        O("Con tarjeta, por favor.", "good", "Prático e seguro!", go="tarjeta", pt="Com cartão, por favor."),
    ]),
  ],
  "desc": [
    T("Vendedora", "Sí, diez por ciento. Te queda en trece quinientos.", "Sim, dez por cento. Fica em treze e quinhentos."),
    B("Ótimo, levo dois.", "Bárbaro, me llevo dos.", ["tres", "compro"]),
    END("desconto", "Final: desconto em efetivo", "Economizou umas lucas! 🤑"),
  ],
  "tarjeta": [
    T("Vendedora", "Perfecto. Insertá la tarjeta acá… Listo. ¿Querés el ticket?", "Perfeito. Insira o cartão aqui… Pronto. Quer o recibo?"),
    Y("Sí, gracias. ¡Chau!", "Sim, obrigado. Tchau!"),
    END("cartao", "Final: pago com cartão", "Compra feita sem andar com muita plata. 💳"),
  ],
  }, "Plata, lucas, vos e desconto em efetivo."))

# ---------------------------------------------------------------- 3
ch.append(chapter("c3", "🥩", "Na parrilla", "En la parrilla",
  {"sky": "dusk", "items": [["🥩", "bob"], ["🍷", "sway"], ["🔥", "pulse"]]},
  {
  "start": [
    N("Noite de parrilla! O argentino janta tarde: antes das 21h o restaurante está vazio. Vocês chegam às 21h30, no horário certo. 😄"),
    T("Mozo", "¡Buenas noches! ¿Mesa para cuántos?", "Boa noite! Mesa para quantos?"),
    G("Você", "you", "Para ___, por favor.", "cuatro", ["cuatro", "cuarto", "cuarenta", "catorce"], "Para quatro, por favor."),
    T("Mozo", "Pasen. Acá tienen la carta. ¿Qué van a tomar?", "Entrem. Aqui está o cardápio. O que vão beber?"),
    EX("Mozo e carta", "Garçom na Argentina é \"mozo\"; o cardápio é \"la carta\". Para chamar: \"¡Disculpá!\" ou um sinal com a mão. Nunca \"psiu\"!", [("¿Me traés la carta?", "Me traz o cardápio?"), ("¡Disculpá!", "Com licença!")]),
    C("Peça as bebidas:", [
        O("Un malbec para mí, una agua sin gas y dos jugos para los chicos.", "good", "Perfeito! Malbec é o vinho símbolo da Argentina.", pt="Um malbec para mim, uma água sem gás e dois sucos para as crianças."),
        O("Dos Coca y ya.", "ok", "Funciona, mas pediu pouco para quatro!", pt="Duas Coca e só."),
    ]),
    T("Mozo", "¿Y para comer? El bife de chorizo está buenísimo.", "E para comer? O bife de chorizo está ótimo."),
    TIP("🥩", "Pontos da carne", "Na Argentina: \"vuelta y vuelta\" (quase cru), \"jugoso\" (malpassado), \"a punto\" (ao ponto), \"cocido\" (bem passado). E \"bife de chorizo\" não é linguiça: é contrafilé!",
        dos=["Provar chimichurri e provoleta", "Pedir \"a punto\" se tiver dúvida"], donts=["Pedir ketchup para a carne 😅"]),
    C("Como você quer a carne?", [
        O("Un bife de chorizo a punto, por favor.", "good", "Ótima escolha!", go="punto", pt="Um bife de chorizo ao ponto, por favor."),
        O("Un bife de chorizo… ¿es salchicha?", "ok", "Pergunta justa! Vamos ver a reação do mozo.", go="salchicha", pt="Um bife de chorizo… é salsicha?"),
    ]),
  ],
  "punto": [
    T("Mozo", "Excelente elección. ¿Algo más? ¿Una provoleta para compartir?", "Excelente escolha. Algo mais? Uma provoleta para dividir?"),
    Y("¡Dale, una provoleta!", "Beleza, uma provoleta!"),
    GO("cuenta"),
  ],
  "salchicha": [
    T("Mozo", "¡No, no! (risas) Es un corte de carne, como el contrafilé de ustedes.", "Não, não! (risos) É um corte de carne, como o contrafilé de vocês."),
    Y("¡Ah, qué bueno! Entonces uno a punto.", "Ah, que bom! Então um ao ponto."),
    GO("cuenta"),
  ],
  "cuenta": [
    N("Depois de um banquete, hora de pedir a conta."),
    B("A conta, por favor.", "La cuenta, por favor.", ["el", "cuento"]),
    T("Mozo", "Acá tienen. El servicio no está incluido.", "Aqui está. O serviço não está incluído."),
    EX("Propina", "Gorjeta é \"propina\". Na Argentina, o normal é deixar uns 10% em dinheiro na mesa. \"Cubierto\" é a taxa de pão e talheres, não é gorjeta.", [("¿La propina está incluida?", "A gorjeta está incluída?")]),
    C("A gorjeta:", [
        O("Deixar 10% de propina em efetivo", "good", "Perfeito, como fazem os argentinos.", go="fim_bom", lang="pt"),
        O("Não deixar nada", "bad", "O mozo ficou triste…", go="fim_ruim", lang="pt"),
    ]),
  ],
  "fim_bom": [
    T("Mozo", "¡Muchas gracias! Vuelvan cuando quieran.", "Muito obrigado! Voltem quando quiserem."),
    END("parrilla", "Final: parrilla perfeita", "Barriga cheia e mozo feliz. ¡Qué noche! 🥩🍷"),
  ],
  "fim_ruim": [
    N("O mozo recolhe os pratos em silêncio. Na Argentina, ele vive muito da propina. 😕", "oops"),
    END("sem_gorjeta", "Final: sem propina", "Da próxima vez, deixe uns 10% em dinheiro na mesa."),
  ],
  }, "Mozo, malbec, bife de chorizo, pontos da carne e propina."))

# ---------------------------------------------------------------- 4
ch.append(chapter("c4", "🚇", "Subte e colectivo", "Subte y colectivo",
  {"sky": "day", "items": [["🚇", "drive"], ["🚌", "drive"], ["🗺️", "sway"]]},
  {
  "start": [
    N("Para circular por Buenos Aires vocês têm o \"subte\" (metrô) e o \"colectivo\" (ônibus). Para os dois, precisa do cartão SUBE."),
    T("Kiosquero", "Hola, ¿qué buscabas?", "Oi, o que você procurava?"),
    C("Peça o cartão:", [
        O("Hola, ¿tenés tarjeta SUBE? Necesito dos.", "good", "Isso! \"Tenés\" é o vos argentino.", pt="Oi, você tem cartão SUBE? Preciso de dois."),
        O("Quiero un ticket de metro.", "ok", "Aqui não se vende bilhete avulso: precisa da SUBE. E metrô é \"subte\".", pt="Quero um bilhete de metrô."),
    ]),
    T("Kiosquero", "Sí. ¿Les cargo saldo?", "Sim. Coloco saldo para vocês?"),
    G("Você", "you", "Sí, ___ diez mil pesos en cada una.", "cargame", ["cargame", "comeme", "llamame", "cantame"], "Sim, coloca dez mil pesos em cada um."),
    N("Agora vocês querem ir até o bairro de La Boca. O Kiko diz que lá não chega o subte: é de colectivo."),
    T("Señora", "¿Se perdieron, chicos?", "Se perderam, pessoal?"),
    C("Pergunte o caminho:", [
        O("Disculpe, señora, ¿qué colectivo va a La Boca?", "good", "Perfeito: \"usted\" para uma senhora desconhecida.", go="ok", pt="Com licença, senhora, que ônibus vai para La Boca?"),
        O("¿Dónde está el autobús para La Boca?", "ok", "Entende-se, mas aqui ônibus é \"colectivo\".", go="ok", pt="Onde está o ônibus para La Boca?"),
    ]),
  ],
  "ok": [
    T("Señora", "Tomá el sesenta y cuatro, en la parada de enfrente. Avisale al chofer que bajás en Caminito.", "Pegue o 64, no ponto em frente. Avise o motorista que você desce no Caminito."),
    EX("Imperativo com vos", "Com \"vos\", o imperativo leva acento no fim: \"tomá\", \"bajá\", \"avisá\", \"mirá\". Com \"usted\": \"tome\", \"baje\", \"mire\".", [("Mirá, ahí viene.", "Olha, aí vem."), ("Bajá acá.", "Desce aqui.")]),
    N("No ônibus, vocês não sabem onde descer."),
    C("Fale com o motorista:", [
        O("Disculpe, ¿me avisa cuando lleguemos a Caminito?", "good", "Ótimo, educado e útil!", go="chega", pt="Com licença, me avisa quando chegarmos ao Caminito?"),
        O("Ficar calado e torcer", "bad", "Arriscado…", go="perdido", lang="pt"),
    ]),
  ],
  "chega": [
    T("Chofer", "¡Caminito! Bajá acá, flaco.", "Caminito! Desce aqui, cara."),
    Y("¡Gracias, muy amable!", "Obrigado, muito gentil!"),
    END("caminito", "Final: chegou no Caminito", "Casinhas coloridas e tango na rua! 🎨"),
  ],
  "perdido": [
    N("Vocês passaram do ponto e foram parar longe! 😅", "oops"),
    B("Com licença, como volto para o Caminito?", "Disculpe, ¿cómo vuelvo a Caminito?", ["voy", "donde"]),
    END("perdido", "Final: passou do ponto", "Uma caminhada extra, mas chegaram. Da próxima vez, peça para avisarem!"),
  ],
  }, "SUBE, subte, colectivo e o imperativo com vos."))

# ---------------------------------------------------------------- 5
ch.append(chapter("c5", "💃", "Feira de San Telmo", "Feria de San Telmo",
  {"sky": "day", "items": [["💃", "sway"], ["🎻", "bob"], ["🛍️", "float"]]},
  {
  "start": [
    N("Domingo é dia de feira em San Telmo: antiguidades, artesanato e casais dançando tango na praça Dorrego."),
    T("Artesano", "¡Hola! ¿Te gusta? Es un mate de calabaza, hecho a mano.", "Oi! Gostou? É uma cuia de cabaça, feita à mão."),
    C("Pergunte o preço:", [
        O("¡Está hermoso! ¿Cuánto sale?", "good", "Perfeito: elogio + preço. Bem argentino!", pt="Está lindo! Quanto custa?"),
        O("¿Cuánto cuesta esto?", "ok", "Correto. \"¿Cuánto sale?\" soa mais local.", pt="Quanto custa isto?"),
    ]),
    T("Artesano", "Treinta lucas, con la bombilla.", "Trinta mil, com a bomba."),
    TIP("🤝", "Pechinchar na feira", "Em feiras de artesanato dá para pedir um descontinho com simpatia, principalmente se comprar mais de uma peça. Em lojas, não.",
        dos=["Sorrir e elogiar", "Oferecer comprar duas peças"], donts=["Ofender o trabalho do artesão", "Pechinchar em loja com preço fixo"]),
    C("O que você faz?", [
        O("Si me llevo dos, ¿me hacés un precio?", "good", "Clássico! Comprar mais é a melhor forma de conseguir desconto.", go="precio", pt="Se eu levar dois, você me faz um preço?"),
        O("¡Muy caro! Te doy diez.", "bad", "Ofender o preço com uma oferta baixíssima não pega bem…", go="caro", pt="Muito caro! Te dou dez."),
    ]),
  ],
  "precio": [
    T("Artesano", "Dale, te dejo los dos en cincuenta.", "Beleza, deixo os dois por cinquenta."),
    B("Fechado! Embrulha para presente?", "¡Trato hecho! ¿Me lo envolvés para regalo?", ["paquete", "compra"]),
    GO("tango"),
  ],
  "caro": [
    T("Artesano", "¿Diez? No, flaco, esto es trabajo de una semana.", "Dez? Não, cara, isso é trabalho de uma semana."),
    Y("Tenés razón, perdón. Me llevo uno a treinta.", "Você tem razão, desculpa. Levo um por trinta."),
    GO("tango"),
  ],
  "tango": [
    N("Na praça, um bailarino de tango convida {spousePt} para dançar! 💃🕺"),
    T("Bailarín", "¿Bailamos un tanguito?", "Vamos dançar um tanguinho?"),
    G("Você", "you", "¡Sí! Pero no sé ___ tango.", "bailar", ["bailar", "cantar", "comer", "tomar"], "Sim! Mas não sei dançar tango."),
    T("Bailarín", "¡No importa! Yo te enseño. Uno, dos, tres…", "Não importa! Eu te ensino. Um, dois, três…"),
    END("tango", "Final: tango em San Telmo", "Uma foto inesquecível dançando tango na praça! 💃📸"),
  ],
  }, "Feira, \"¿cuánto sale?\", pechincha simpática e tango."))

# ---------------------------------------------------------------- 6
ch.append(chapter("c6", "🧉", "Mate e despedida", "Mate y despedida",
  {"sky": "dusk", "items": [["🧉", "bob"], ["🌳", "sway"], ["🛫", "fly"]]},
  {
  "start": [
    N("Último dia! Vocês conheceram uma família argentina no hotel, e eles convidam para tomar mate no parque de Palermo."),
    T("Sofía", "¿Tomás mate? Es amargo, eh.", "Você toma mate? É amargo, hein."),
    TIP("🧉", "A roda de mate", "O \"cebador\" prepara e passa a cuia. Você toma tudo e devolve para ele. Não mexa na bomba! E atenção: dizer \"gracias\" significa \"não quero mais\".",
        dos=["Tomar tudo antes de devolver", "Devolver sempre para quem ceba"], donts=["Mexer na bombilla", "Dizer \"gracias\" se quiser outro"]),
    C("Você recebe a cuia:", [
        O("Tomar tudo e devolver para a Sofía sem dizer nada", "good", "Perfeito! É assim que se faz.", go="mais", lang="pt"),
        O("Mexer a bomba para misturar", "bad", "Ihh! Isso entope o mate…", go="bomba", lang="pt"),
    ]),
  ],
  "bomba": [
    T("Sofía", "¡Nooo, la bombilla no se toca! (risas)", "Nãooo, a bomba não se mexe! (risos)"),
    Y("¡Perdón! No sabía.", "Desculpa! Eu não sabia."),
    GO("mais"),
  ],
  "mais": [
    T("Sofía", "¿Otro?", "Mais um?"),
    C("Você já está satisfeit{o}:", [
        O("No, gracias. ¡Estaba riquísimo!", "good", "Isso! O \"gracias\" encerra a sua vez na roda.", pt="Não, obrigado. Estava delicioso!"),
        O("Gracias… (e esperar mais um)", "ok", "Ninguém vai te passar mais: \"gracias\" quer dizer que chega!", pt="Obrigado…"),
    ]),
    N("Hora de ir para o aeroporto. Sofía dá um beijo no rosto de cada um: na Argentina, até homens se cumprimentam com um beijo."),
    T("Sofía", "¡Fue un placer! Volvé pronto, ¿eh?", "Foi um prazer! Volte logo, hein?"),
    B("Obrigado por tudo. Vamos voltar!", "Gracias por todo. ¡Vamos a volver!", ["para", "venir"]),
    EX("Despedidas rioplatenses", "Para se despedir: \"¡Chau!\", \"¡Nos vemos!\", \"¡Cuidate!\". E o argentino ama um \"¡Suerte!\".", [("¡Chau, nos vemos!", "Tchau, até mais!"), ("¡Cuidate mucho!", "Se cuida!")]),
    END("volta", "Final: hasta pronto, Buenos Aires", "Parabéns! Vocês completaram a Aventura em Buenos Aires. 🇦🇷✈️🇧🇷 Repita os capítulos para descobrir outros caminhos!"),
  ],
  }, "Roda de mate, \"gracias\" que encerra e despedidas."))

ISLANDS = {'c1': ['🛂', '✈️'], 'c2': ['💵', '🏦'], 'c3': ['🥩', '🍷'], 'c4': ['🚇', '🚌'], 'c5': ['💃', '🎻'], 'c6': ['🧉', '🇧🇷']}
for c in ch:
    c["island"] = ISLANDS[c["id"]]

trip = {
  "id": "es-argentina",
  "title": "Aventura em Buenos Aires",
  "titleEn": "Aventura en Buenos Aires",
  "emoji": "🇦🇷",
  "intro": "Migração em Ezeiza, plata e lucas, parrilla, subte e colectivo, feira de San Telmo e a roda de mate. Tudo em espanhol rioplatense, com \"vos\" e \"che\".",
  "chapters": ch,
  "theme": "tango",
  "route": "🛫 São Paulo → Buenos Aires",
  "boss": {"name": "O Patovica do Boliche", "emoji": "🕴️", "intro": "O Patovica (segurança) do boliche só deixa entrar quem fala espanhol de verdade! Mostre tudo o que você aprendeu em Buenos Aires."},
}
root = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'es', 'trips')
os.makedirs(root, exist_ok=True)
save_trip(trip, root)
for c in ch:
    print(c["id"], len(c["nodes"]), "nós,", len(c["endings"]), "finais")
