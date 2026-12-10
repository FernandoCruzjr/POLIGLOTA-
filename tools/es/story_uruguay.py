# Aventura no Uruguai — história ramificada em espanhol rioplatense (uruguaio).
# Gera data/es/trips/es-uruguay.json.  Rodar:  python3 tools/es/story_uruguay.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import story_dsl
from story_dsl import *

story_dsl.ORDER = ["es-argentina", "es-uruguay", "es-chile"]
ch = []

# ---------------------------------------------------------------- 1
ch.append(chapter("c1", "⛴️", "Barco para Colonia", "Buquebus a Colonia",
  {"sky": "sea", "items": [["⛴️", "swim"], ["🌊", "wave"], ["🐦", "fly"]]},
  {
  "start": [
    N("¡Hola, {name}! Professor Kiko 🎓🦜 aqui. De Buenos Aires, vocês atravessam o Rio da Prata de barco até Colonia del Sacramento, no Uruguai. Uma hora de viagem!"),
    TIP("🇺🇾", "O espanhol uruguaio", "O uruguaio também usa \"vos\" e o \"ll\" chiado, como o argentino. Mas tem marcas próprias: \"ta\" (tá bom), \"bo\" (ei, cara), \"capaz\" (talvez) e \"¿viste?\" no fim das frases.",
        dos=["Dizer \"ta\" para concordar", "Cumprimentar com \"buen día\""], donts=["Chamar o uruguaio de argentino! 😅"]),
    T("Funcionaria", "Buen día. Pasaportes o cédulas, por favor. ¿Viajan juntos?", "Bom dia. Passaportes ou identidades, por favor. Viajam juntos?"),
    C("Responda:", [
        O("Sí, somos una familia: mi {spouse}, los chicos y yo.", "good", "Perfeito! \"Los chicos\" = as crianças.", pt="Sim, somos uma família: {spousePt}, as crianças e eu."),
        O("Sí.", "ok", "Correto, mas um pouco seco.", pt="Sim."),
    ]),
    N("A migração é feita uma vez só, com oficiais argentinos e uruguaios lado a lado. Prático!"),
    T("Funcionaria", "Ta. Embarque por la puerta tres. ¡Buen viaje!", "Tá. Embarque pelo portão três. Boa viagem!"),
    N("No barco, um uruguaio puxa conversa."),
    T("Gonzalo", "¿De dónde son? ¿Argentinos?", "De onde vocês são? Argentinos?"),
    C("O que você diz?", [
        O("No, somos brasileños, de São Paulo. ¿Y vos?", "good", "Ótimo! E devolveu a pergunta com \"vos\".", go="charla", pt="Não, somos brasileiros, de São Paulo. E você?"),
        O("¿Y vos sos argentino?", "bad", "Perguntar se um uruguaio é argentino… ih! 😬", go="ofende", pt="E você é argentino?"),
    ]),
  ],
  "charla": [
    T("Gonzalo", "¡Brasileños! Yo soy de Montevideo. Capaz que nos vemos por allá.", "Brasileiros! Eu sou de Montevidéu. Talvez a gente se veja por lá."),
    EX("Capaz", "No Uruguai, \"capaz\" quer dizer \"talvez\": \"capaz que llueve\" = talvez chova.", [("Capaz que vamos mañana.", "Talvez a gente vá amanhã.")]),
    END("amigo", "Final: amigo uruguaio", "Vocês chegaram a Colonia com uma dica de restaurante e um amigo novo. 🇺🇾"),
  ],
  "ofende": [
    T("Gonzalo", "¿Argentino yo? ¡No, bo! Soy uruguayo, de Montevideo.", "Eu, argentino? Não, cara! Sou uruguaio, de Montevidéu."),
    Y("¡Perdón! Somos brasileños y todavía no distinguimos los acentos.", "Desculpa! Somos brasileiros e ainda não distinguimos os sotaques."),
    T("Gonzalo", "(risas) Ta, te perdono. Pero no lo hagas de nuevo, ¿eh?", "(risos) Tá, te perdoo. Mas não faça de novo, hein?"),
    END("gafe", "Final: gafe perdoada", "Lição aprendida: uruguaio é uruguaio! 🇺🇾"),
  ],
  }, "Buquebus, \"ta\", \"bo\", \"capaz\" e nunca confundir uruguaio com argentino."))

# ---------------------------------------------------------------- 2
ch.append(chapter("c2", "🚲", "Colonia de bicicleta", "Colonia en bici",
  {"sky": "day", "items": [["🚲", "drive"], ["🏘️", "bob"], ["🌳", "sway"]]},
  {
  "start": [
    N("Colonia del Sacramento tem ruas de pedra do tempo dos portugueses! O melhor jeito de conhecer é de bicicleta ou de carrinho de golfe."),
    T("Encargado", "¡Hola! ¿Qué precisan?", "Oi! Do que precisam?"),
    EX("Precisar", "No Uruguai é muito comum \"precisar\" no lugar de \"necesitar\": \"¿Qué precisás?\". Igualzinho ao português!", [("Preciso un baño.", "Preciso de um banheiro.")]),
    C("Peça para alugar:", [
        O("Queremos alquilar cuatro bicicletas por tres horas.", "good", "Perfeito! Alugar é \"alquilar\".", go="bici", pt="Queremos alugar quatro bicicletas por três horas."),
        O("¿Tienen carritos de golf? Somos cuatro.", "good", "Ótima escolha para descansar as pernas!", go="carrito", pt="Têm carrinhos de golfe? Somos quatro."),
    ]),
  ],
  "bici": [
    T("Encargado", "Ta. Son cuatrocientos pesos uruguayos por bici. ¿Quieren cascos?", "Tá. São quatrocentos pesos uruguaios por bicicleta. Querem capacetes?"),
    G("Você", "you", "Sí, cascos para ___, por favor.", "todos", ["todos", "nadie", "nada", "nunca"], "Sim, capacetes para todos, por favor."),
    GO("faro"),
  ],
  "carrito": [
    T("Encargado", "Sí. ¿Tiene licencia de conducir?", "Sim. Tem carteira de motorista?"),
    B("Sim, aqui está a minha carteira.", "Sí, acá está mi licencia.", ["carnet", "aquí"]),
    GO("faro"),
  ],
  "faro": [
    N("Vocês passeiam pela Calle de los Suspiros e chegam ao farol."),
    T("Guía", "El faro está abierto. ¿Quieren subir? Son ciento dieciocho escalones.", "O farol está aberto. Querem subir? São cento e dezoito degraus."),
    C("Vocês sobem?", [
        O("¡Dale, subimos! La vista debe ser increíble.", "good", "Vale a pena! A vista do Rio da Prata é linda.", go="vista", pt="Bora, vamos subir! A vista deve ser incrível."),
        O("No, gracias, estamos muy cansados.", "ok", "Compreensível depois de pedalar!", go="sorvete", pt="Não, obrigado, estamos muito cansados."),
    ]),
  ],
  "vista": [
    N("Lá de cima, dá até para ver Buenos Aires no horizonte num dia claro! 🌅"),
    Y("¡Qué lindo! Se ve Buenos Aires.", "Que lindo! Dá para ver Buenos Aires."),
    END("farol", "Final: vista do farol", "Pôr do sol inesquecível em Colonia. 🌅"),
  ],
  "sorvete": [
    T("Heladero", "¿Un heladito? Tenemos dulce de leche y frutilla.", "Um sorvetinho? Temos doce de leite e morango."),
    EX("Frutilla", "Morango no Uruguai, Argentina e Chile é \"frutilla\". Na Espanha e no México é \"fresa\".", [("Un helado de frutilla, por favor.", "Um sorvete de morango, por favor.")]),
    END("sorvete", "Final: sorvete de doce de leite", "Doce de leite uruguaio, o melhor do mundo (segundo os uruguaios). 🍦"),
  ],
  }, "Alquilar, precisar, o farol e frutilla."))

# ---------------------------------------------------------------- 3
ch.append(chapter("c3", "🥪", "Chivito em Montevidéu", "Chivito en Montevideo",
  {"sky": "day", "items": [["🥪", "bob"], ["🍟", "float"], ["🏙️", "sway"]]},
  {
  "start": [
    N("Montevidéu! Hora de provar o prato nacional: o chivito, um sanduíche gigante de carne, presunto, queijo, ovo, alface e tomate, com batata frita."),
    T("Moza", "¡Buenas! ¿Ya saben qué van a pedir?", "Olá! Já sabem o que vão pedir?"),
    C("Faça o pedido:", [
        O("Dos chivitos al plato para compartir, por favor.", "good", "Esperto! O chivito é enorme: um para dois basta.", pt="Dois chivitos no prato para dividir, por favor."),
        O("Cuatro chivitos.", "ok", "Hmm… são gigantes! Vai sobrar muito.", pt="Quatro chivitos."),
    ]),
    T("Moza", "¿Y para tomar?", "E para beber?"),
    G("Você", "you", "Una ___ de agua mineral y dos refrescos.", "botella", ["botella", "bolsa", "caja", "taza"], "Uma garrafa de água mineral e dois refrigerantes."),
    N("Enquanto esperam, a mesa ao lado está tomando mate e conversando sobre futebol."),
    T("Vecino", "¿Brasileños? ¡Qué partido el del Maracanazo, eh! (risas)", "Brasileiros? Que jogo aquele do Maracanazo, hein! (risos)"),
    TIP("⚽", "O Maracanazo", "Em 1950, o Uruguai venceu o Brasil no Maracanã e foi campeão do mundo. Os uruguaios adoram lembrar disso, sempre com bom humor!",
        dos=["Levar na esportiva", "Falar de futebol com simpatia"], donts=["Ficar bravo com a provocação"]),
    C("Responda:", [
        O("(risas) ¡Ta, ta! Pero tenemos cinco Copas, ¿eh?", "good", "Na esportiva e com \"ta\"! Os uruguaios vão adorar.", go="futebol", pt="(risos) Tá, tá! Mas temos cinco Copas, hein?"),
        O("No me gusta el fútbol.", "ok", "Tudo bem, mas a conversa acabou ali…", go="conta", pt="Não gosto de futebol."),
    ]),
  ],
  "futebol": [
    T("Vecino", "¡Jaja, bien ahí! ¿Querés probar el mate?", "Haha, mandou bem! Quer provar o mate?"),
    Y("¡Sí, con mucho gusto!", "Sim, com muito prazer!"),
    GO("conta"),
  ],
  "conta": [
    B("A conta, por favor. Aceitam cartão?", "La cuenta, por favor. ¿Aceptan tarjeta?", ["acepta", "plata"]),
    T("Moza", "Sí. Y con tarjeta extranjera tienen devolución del IVA en restaurantes.", "Sim. E com cartão estrangeiro vocês têm devolução do imposto nos restaurantes."),
    EX("Devolução do IVA", "No Uruguai, turista que paga com cartão estrangeiro em restaurantes recebe desconto do imposto (IVA). Vale a pena!", [("¿Tienen devolución del IVA?", "Têm devolução do IVA?")]),
    END("chivito", "Final: chivito e amizade", "Barriga cheia em Montevidéu! 🥪🇺🇾"),
  ],
  }, "Chivito, Maracanazo na esportiva e desconto do IVA."))

# ---------------------------------------------------------------- 4
ch.append(chapter("c4", "🏖️", "Praia em Punta del Este", "Playa en Punta del Este",
  {"sky": "day", "items": [["🏖️", "bob"], ["☀️", "spin"], ["✋", "wave"]]},
  {
  "start": [
    N("Punta del Este, a praia mais famosa do Uruguai! Lá está a escultura gigante da mão saindo da areia: \"Los Dedos\"."),
    T("Bañero", "¡Buenas! Hoy hay bandera roja en la Brava. Mejor vayan a la Mansa.", "Olá! Hoje tem bandeira vermelha na Brava. Melhor irem à Mansa."),
    EX("Brava e Mansa", "Punta del Este tem dois lados: a Playa Brava, de mar aberto e ondas fortes, e a Playa Mansa, de águas calmas. \"Bañero\" é o salva-vidas.", [("¿Se puede nadar acá?", "Pode nadar aqui?")]),
    C("O que vocês fazem?", [
        O("Gracias por avisar. Vamos a la Mansa con los chicos.", "good", "Sábio! Com crianças, praia calma.", go="mansa", pt="Obrigado por avisar. Vamos para a Mansa com as crianças."),
        O("Ir à Brava mesmo assim para tirar foto na mão", "ok", "Foto sim, mas nada de entrar no mar!", go="dedos", lang="pt"),
    ]),
  ],
  "dedos": [
    N("Vocês tiram a foto clássica nos Dedos. As crianças querem entrar no mar…"),
    T("Bañero", "¡Eh! ¡Salgan del agua! ¡Hay corriente!", "Ei! Saiam da água! Tem correnteza!"),
    Y("¡Perdón! Ya salimos.", "Desculpa! Já estamos saindo."),
    GO("mansa"),
  ],
  "mansa": [
    N("Na Mansa, o sol está fortíssimo. Vocês esqueceram o protetor solar!", "oops"),
    G("Você", "you", "Disculpe, ¿dónde puedo comprar ___ solar?", "protector", ["protector", "profesor", "proyector", "producto"], "Com licença, onde posso comprar protetor solar?"),
    T("Vendedor", "Acá mismo tengo. ¿Factor cincuenta?", "Aqui mesmo eu tenho. Fator cinquenta?"),
    C("Responda:", [
        O("Sí, el cincuenta para los chicos, por favor.", "good", "Perfeito!", pt="Sim, o cinquenta para as crianças, por favor."),
        O("No, no necesitamos.", "bad", "Com o sol uruguaio de verão? Cuidado…", go="queimado", pt="Não, não precisamos."),
    ]),
    END("praia", "Final: dia perfeito na praia", "Sol, mar calmo e protetor solar. ☀️🏖️"),
  ],
  "queimado": [
    N("No fim do dia, todos estão vermelhos como camarão! 🦐", "oops"),
    B("Estamos queimados de sol.", "Estamos quemados por el sol.", ["quemando", "luna"]),
    END("queimado", "Final: vermelhos de sol", "Amanhã é dia de farmácia…"),
  ],
  }, "Playa Brava e Mansa, bañero e protetor solar."))

# ---------------------------------------------------------------- 5
ch.append(chapter("c5", "💊", "Na farmácia", "En la farmacia",
  {"sky": "day", "items": [["💊", "pulse"], ["🤒", "bob"], ["🏥", "float"]]},
  {
  "start": [
    N("Um dos filhos acordou com dor de barriga e um pouco de febre. Vocês vão à farmácia."),
    T("Farmacéutica", "Buen día, ¿en qué te puedo ayudar?", "Bom dia, em que posso te ajudar?"),
    C("Explique o problema:", [
        O("Mi hijo tiene dolor de panza y un poco de fiebre.", "good", "Perfeito! \"Panza\" é barriga, bem rioplatense.", pt="Meu filho está com dor de barriga e um pouco de febre."),
        O("Mi hijo está malo.", "ok", "Entende-se, mas diga os sintomas.", pt="Meu filho está doente."),
    ]),
    T("Farmacéutica", "¿Cuántos años tiene? ¿Desde cuándo está así?", "Quantos anos ele tem? Desde quando está assim?"),
    G("Você", "you", "Tiene ocho años. Está así ___ anoche.", "desde", ["desde", "hasta", "hace", "para"], "Tem oito anos. Está assim desde ontem à noite."),
    TIP("💊", "Remédios no exterior", "Leve o nome do princípio ativo, não da marca: \"paracetamol\", \"ibuprofeno\". Marcas mudam de país para país.",
        dos=["Dizer idade e peso da criança", "Perguntar a dose: \"¿cada cuántas horas?\""], donts=["Dar remédio de adulto para criança"]),
    T("Farmacéutica", "Le doy paracetamol en jarabe. Cinco mililitros cada seis horas.", "Vou te dar paracetamol em xarope. Cinco mililitros a cada seis horas."),
    C("Confirme a dose:", [
        O("Cinco mililitros cada seis horas. ¿Y si no mejora?", "good", "Excelente: repetiu a dose e perguntou o próximo passo.", go="medico", pt="Cinco mililitros a cada seis horas. E se não melhorar?"),
        O("Ta, gracias.", "ok", "Tudo bem, mas repetir a dose evita erros.", go="fim", pt="Tá, obrigado."),
    ]),
  ],
  "medico": [
    T("Farmacéutica", "Si no mejora en dos días, vayan a la emergencia del hospital.", "Se não melhorar em dois dias, vão ao pronto-socorro do hospital."),
    EX("Emergencia", "Pronto-socorro em espanhol é \"emergencia\" ou \"guardia\" (na Argentina). Ambulância: \"ambulancia\".", [("¿Dónde queda la emergencia?", "Onde fica o pronto-socorro?")]),
    GO("fim"),
  ],
  "fim": [
    B("Muito obrigado pela ajuda.", "Muchas gracias por la ayuda.", ["mucho", "ayudar"]),
    N("No dia seguinte, o pequeno já está correndo na praia de novo! 🏃"),
    END("farmacia", "Final: tudo resolvido", "Saúde em dia e vocabulário novo! 💊"),
  ],
  }, "Sintomas, \"panza\", paracetamol e \"cada seis horas\"."))

# ---------------------------------------------------------------- 6
ch.append(chapter("c6", "🥁", "Candombe e despedida", "Candombe y despedida",
  {"sky": "night", "items": [["🥁", "bob"], ["🌙", "float"], ["🛫", "fly"]]},
  {
  "start": [
    N("Última noite em Montevidéu, no bairro Sur. Vocês ouvem tambores: é o candombe, ritmo afro-uruguaio patrimônio da humanidade!"),
    T("Tamborilero", "¿Quieren probar el tambor? ¡Vengan!", "Querem experimentar o tambor? Venham!"),
    C("Vocês aceitam?", [
        O("¡Sí! ¿Cómo se toca?", "good", "Ótimo! Curiosidade abre portas.", go="toca", pt="Sim! Como se toca?"),
        O("Preferimos mirar, gracias.", "ok", "Tudo bem, mas perderam uma experiência e tanto!", go="tchau", pt="Preferimos olhar, obrigado."),
    ]),
  ],
  "toca": [
    T("Tamborilero", "Mano izquierda abierta, la derecha con el palo. ¡Así! ¡Bien ahí!", "Mão esquerda aberta, a direita com a baqueta. Assim! Mandou bem!"),
    Y("¡Qué divertido! ¡Me encanta el candombe!", "Que divertido! Adoro o candombe!"),
    GO("tchau"),
  ],
  "tchau": [
    N("No dia seguinte, no aeroporto de Carrasco, o Gonzalo do barco aparece para se despedir!"),
    T("Gonzalo", "¿Y? ¿Qué les pareció el paisito?", "E aí? O que acharam do paisito?"),
    EX("El paisito", "Os uruguaios chamam o próprio país, com carinho, de \"el paisito\" (o paisinho).", [("Me encanta el paisito.", "Adoro o paisinho.")]),
    C("Responda:", [
        O("¡Nos encantó! La gente es muy amable. Capaz que volvemos el año que viene.", "good", "Perfeito! E ainda usou o \"capaz\" uruguaio.", pt="Adoramos! O povo é muito gentil. Talvez a gente volte no ano que vem."),
        O("Bien.", "ok", "Hmm, seco para uma despedida.", pt="Bem."),
    ]),
    B("Obrigado por tudo. Até a próxima!", "Gracias por todo. ¡Hasta la próxima!", ["luego", "nada"]),
    END("volta", "Final: hasta la próxima, Uruguay", "Parabéns! Vocês completaram a Aventura no Uruguai. 🇺🇾✈️🇧🇷 Repita os capítulos para descobrir outros caminhos!"),
  ],
  }, "Candombe, \"el paisito\" e a despedida em Carrasco."))

ISLANDS = {'c1': ['⛴️', '🌊'], 'c2': ['🚲', '🏘️'], 'c3': ['🥪', '🧉'], 'c4': ['🏖️', '✋'], 'c5': ['💊', '🤒'], 'c6': ['🥁', '🇧🇷']}
for c in ch:
    c["island"] = ISLANDS[c["id"]]

trip = {
  "id": "es-uruguay",
  "title": "Aventura no Uruguai",
  "titleEn": "Aventura en Uruguay",
  "emoji": "🇺🇾",
  "intro": "Barco até Colonia, bicicleta nas ruas de pedra, chivito em Montevidéu, praia em Punta del Este, farmácia e candombe. Com \"ta\", \"bo\" e \"capaz\".",
  "chapters": ch,
  "theme": "rambla",
  "route": "⛴️ Buenos Aires → Colonia → Montevidéu",
  "boss": {"name": "O Gaúcho Matrero", "emoji": "🤠", "intro": "O Gaúcho Matrero desafia você no meio do campo uruguaio! Só passa quem fala espanhol de verdade."},
}
root = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'es', 'trips')
os.makedirs(root, exist_ok=True)
save_trip(trip, root)
for c in ch:
    print(c["id"], len(c["nodes"]), "nós,", len(c["endings"]), "finais")
