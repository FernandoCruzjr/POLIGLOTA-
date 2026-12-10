"""Gera data/es/patterns.json (Frases que se encaixam, em espanhol).
Mesmas molduras e finais do inglês (tools/patterns_src.json); aqui só o texto em espanhol.
Cada final: "final|frase completa" (o final precisa aparecer dentro da frase)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from es_pron import pron
ROOT = os.path.join(HERE, '..', '..')

FRAMES = {
 'where-is': ('¿Dónde está', 'Use para perguntar onde fica um lugar; troque só o final. Para "onde fica" também se diz "¿Dónde queda...?".', '''
el baño|¿Dónde está el baño?
la estación de tren|¿Dónde está la estación de tren?
la salida|¿Dónde está la salida?
la entrada|¿Dónde está la entrada?
el ascensor|¿Dónde está el ascensor?
la farmacia|¿Dónde está la farmacia?
la parada de colectivo|¿Dónde está la parada de colectivo?
el cajero|¿Dónde está el cajero?
el hotel|¿Dónde está el hotel?
el museo|¿Dónde está el museo?
la playa|¿Dónde está la playa?
el supermercado|¿Dónde está el supermercado?
el hospital|¿Dónde está el hospital?
la comisaría|¿Dónde está la comisaría?
la parada de taxis|¿Dónde está la parada de taxis?
la boletería|¿Dónde está la boletería?
la puerta de embarque|¿Dónde está la puerta de embarque?
el restaurante|¿Dónde está el restaurante?
el parque|¿Dónde está el parque?
el subte|¿Dónde está el subte?'''),
 'can-i-have': ('¿Me da', 'Jeito educado de pedir algo em restaurantes, lojas e hotéis; acrescente "por favor" no final. Com "vos": "¿Me das...?"; mais formal: "¿Me podría dar...?".', '''
la cuenta|¿Me da la cuenta?
la carta|¿Me da la carta?
un vaso de agua|¿Me da un vaso de agua?
un café|¿Me da un café?
una bolsa|¿Me da una bolsa?
el ticket|¿Me da el ticket?
la clave del wifi|¿Me da la clave del wifi?
una mesa para dos|¿Me da una mesa para dos?
otra servilleta|¿Me da otra servilleta?
un poco de hielo|¿Me da un poco de hielo?
un tenedor|¿Me da un tenedor?
un mapa|¿Me da un mapa?
una manta|¿Me da una manta?
una toalla|¿Me da una toalla?
una cuchara|¿Me da una cuchara?
un poco de pan|¿Me da un poco de pan?
un talle más chico|¿Me da un talle más chico?
un descuento|¿Me da un descuento?
la llave|¿Me da la llave?
un sorbete|¿Me da un sorbete?'''),
 'i-would-like': ('Quisiera', 'Forma educada de dizer o que você quer ao pedir comida, reservar ou comprar algo. Mais direto: "Quiero...".', '''
un café|Quisiera un café.
hacer el check-in|Quisiera hacer el check-in.
hacer el check-out|Quisiera hacer el check-out.
comprar un pasaje|Quisiera comprar un pasaje.
un asiento de ventanilla|Quisiera un asiento de ventanilla.
un asiento de pasillo|Quisiera un asiento de pasillo.
este|Quisiera este.
el pollo|Quisiera el pollo.
un poco de agua|Quisiera un poco de agua.
una habitación por dos noches|Quisiera una habitación por dos noches.
pagar con tarjeta|Quisiera pagar con tarjeta.
hacer una reserva|Quisiera hacer una reserva.
una copa de vino|Quisiera una copa de vino.
la opción vegetariana|Quisiera la opción vegetariana.
ver la carta|Quisiera ver la carta.
un taxi|Quisiera un taxi.'''),
 'how-much': ('¿Cuánto sale', 'Use para perguntar o preço; aponte e diga "esto" se não souber o nome. Também: "¿Cuánto cuesta...?".', '''
esto|¿Cuánto sale esto?
eso|¿Cuánto sale eso?
el pasaje|¿Cuánto sale el pasaje?
una habitación|¿Cuánto sale una habitación?
el taxi al aeropuerto|¿Cuánto sale el taxi al aeropuerto?
un café|¿Cuánto sale un café?
esta camisa|¿Cuánto sale esta camisa?
la entrada|¿Cuánto sale la entrada?
una botella de agua|¿Cuánto sale una botella de agua?
el boleto de colectivo|¿Cuánto sale el boleto de colectivo?
una noche|¿Cuánto sale una noche?
todo|¿Cuánto sale todo?
la excursión|¿Cuánto sale la excursión?
esta cartera|¿Cuánto sale esta cartera?'''),
 'do-you-have': ('¿Tiene', 'Use para saber se uma loja, hotel ou restaurante tem o que você precisa. Com "vos": "¿Tenés...?"; no plural: "¿Tienen...?".', '''
un cargador|¿Tiene un cargador?
un mapa|¿Tiene un mapa?
una habitación para esta noche|¿Tiene una habitación para esta noche?
wifi|¿Tiene wifi?
una carta en portugués|¿Tiene una carta en portugués?
esto en un talle más grande|¿Tiene esto en un talle más grande?
comida vegetariana|¿Tiene comida vegetariana?
un paraguas|¿Tiene un paraguas?
cambio|¿Tiene cambio?
una birome|¿Tiene una birome?
alguna mesa libre|¿Tiene alguna mesa libre?
una habitación con vista|¿Tiene una habitación con vista?
protector solar|¿Tiene protector solar?
agua|¿Tiene agua?
uno más chico|¿Tiene uno más chico?
reserva|¿Tiene reserva?'''),
 'is-there': ('¿Hay', 'Use para descobrir se existe um lugar por perto. "Hay" serve para singular e plural e não muda nunca.', '''
una farmacia|¿Hay una farmacia cerca de acá?
un banco|¿Hay un banco cerca de acá?
un cajero|¿Hay un cajero cerca de acá?
un supermercado|¿Hay un supermercado cerca de acá?
un restaurante|¿Hay un restaurante cerca de acá?
un hotel|¿Hay un hotel cerca de acá?
un hospital|¿Hay un hospital cerca de acá?
una parada de colectivo|¿Hay una parada de colectivo cerca de acá?
una estación de servicio|¿Hay una estación de servicio cerca de acá?
una panadería|¿Hay una panadería cerca de acá?
un parque|¿Hay un parque cerca de acá?
una estación de subte|¿Hay una estación de subte cerca de acá?
un café|¿Hay un café cerca de acá?
una librería|¿Hay una librería cerca de acá?'''),
 'i-need': ('Necesito', 'Use para dizer do que você precisa, inclusive em emergências. Com verbo é direto, sem "de": "Necesito ir".', '''
un médico|Necesito un médico.
ayuda|Necesito ayuda.
un taxi|Necesito un taxi.
un cargador|Necesito un cargador.
ir al aeropuerto|Necesito ir al aeropuerto.
una farmacia|Necesito una farmacia.
agua|Necesito agua.
un baño|Necesito un baño.
más tiempo|Necesito más tiempo.
cambiar plata|Necesito cambiar plata.
un ticket|Necesito un ticket.
descansar|Necesito descansar.
un pasaje nuevo|Necesito un pasaje nuevo.
indicaciones|Necesito indicaciones para llegar.'''),
 'where-buy': ('¿Dónde puedo comprar', 'Use para descobrir onde comprar algo que você precisa na viagem.', '''
un chip|¿Dónde puedo comprar un chip?
entradas|¿Dónde puedo comprar entradas?
un pasaje de micro|¿Dónde puedo comprar un pasaje de micro?
agua|¿Dónde puedo comprar agua?
protector solar|¿Dónde puedo comprar protector solar?
recuerdos|¿Dónde puedo comprar recuerdos?
un adaptador|¿Dónde puedo comprar un adaptador?
remedios|¿Dónde puedo comprar remedios?
un cargador de celular|¿Dónde puedo comprar un cargador de celular?
un paraguas|¿Dónde puedo comprar un paraguas?
fruta fresca|¿Dónde puedo comprar fruta fresca?
la tarjeta SUBE|¿Dónde puedo comprar la tarjeta SUBE?'''),
}
PT_FIX = {('do-you-have', 4): 'Você tem um cardápio em português?', ('where-buy', 11): 'Onde posso comprar o cartão SUBE (transporte de Buenos Aires)?',
          ('i-need', 13): 'Eu preciso saber como chegar.'}

src = json.load(open(os.path.join(ROOT, 'tools', 'patterns_src.json')))
frames = []
for f in src['frames']:
    start, tip, block = FRAMES[f['id']]
    lines = [l for l in block.strip().split('\n') if l.strip()]
    assert len(lines) == len(f['endings']), (f['id'], len(lines), len(f['endings']))
    nf = {'id': f['id'], 'emoji': f['emoji'], 'start': start.replace('¿', ''), 'startPt': f['startPt'], 'startPron': pron(start), 'tip': tip, 'endings': []}
    for i, (e, line) in enumerate(zip(f['endings'], lines)):
        end, full = line.split('|')
        assert end in full, (end, full)
        nf['endings'].append({'emoji': e['emoji'], 'end': end, 'en': full, 'pt': PT_FIX.get((f['id'], i), e['pt']), 'pron': pron(full), 'id': f"es-{f['id']}.{i}"})
    frames.append(nf)
json.dump({'frames': frames}, open(os.path.join(ROOT, 'data', 'es', 'patterns.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('padrões:', len(frames), sum(len(f['endings']) for f in frames))
