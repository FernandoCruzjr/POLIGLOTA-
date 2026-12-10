"""Gera data/es/course.json (curso de espanhol do Cone Sul). Rode: python3 tools/es/make_course.py"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from es_pron import pron

ROOT = os.path.join(os.path.dirname(__file__), '..', '..')

U = [
 ('u1', '¡Hola!', 'Primeiros passos', [
  ('u1l1', 'Cumprimentos', 'Saludos', [
   ('¡Hola!', 'Olá! / Oi!', 'Serve para qualquer hora e qualquer pessoa.'),
   ('¡Buen día!', 'Bom dia!', 'Na Argentina e no Uruguai se diz "buen día"; no Chile, "buenos días".'),
   ('¡Buenas tardes!', 'Boa tarde!', ''),
   ('¡Buenas noches!', 'Boa noite!', 'Serve para chegar E para se despedir à noite.'),
   ('¡Buenas!', 'Oi! (curto, informal)', 'Muito usado ao entrar numa loja ou num bar: "¡Buenas!".'),
   ('¿Cómo estás?', 'Como você está?', 'Com "tú" (Chile). Na Argentina/Uruguai, com "vos" também se usa "¿Cómo andás?".'),
   ('¿Qué tal?', 'Tudo bem? / E aí?', ''),
   ('Bien, gracias. ¿Y vos?', 'Bem, obrigado(a). E você?', '"Vos" é o "você" informal da Argentina e do Uruguai. No Chile: "¿Y tú?".'),
   ('¡Chau!', 'Tchau!', 'Na Argentina e no Uruguai escreve-se "chau"; no Chile, "chao".'),
   ('¡Hasta luego!', 'Até logo!', ''),
   ('¡Nos vemos!', 'A gente se vê!', ''),
  ]),
  ('u1l2', 'Apresentações', 'Presentaciones', [
   ('¿Cómo te llamás?', 'Como você se chama?', 'Com "vos" (Argentina/Uruguai). Com "tú" (Chile): "¿Cómo te llamas?".'),
   ('Me llamo Ana.', 'Meu nome é Ana.', ''),
   ('Mucho gusto.', 'Muito prazer.', 'Também: "Encantado" (homem) / "Encantada" (mulher).'),
   ('¿De dónde sos?', 'De onde você é?', 'Com "vos": "sos". Com "tú": "¿De dónde eres?". Com "usted": "¿De dónde es?".'),
   ('Soy de Brasil.', 'Eu sou do Brasil.', 'Sem artigo: "de Brasil", não "del Brasil".'),
   ('Soy brasileño. / Soy brasileña.', 'Sou brasileiro. / Sou brasileira.', ''),
   ('¿Cuántos años tenés?', 'Quantos anos você tem?', 'Com "tú": "¿Cuántos años tienes?".'),
   ('Tengo veinte años.', 'Eu tenho vinte anos.', 'Igual ao português: a idade usa o verbo "tener".'),
   ('Este es mi amigo. / Esta es mi amiga.', 'Este é meu amigo. / Esta é minha amiga.', ''),
  ]),
  ('u1l3', 'Números', 'Números', [
   ('uno', 'um', ''), ('dos', 'dois', ''), ('tres', 'três', ''), ('cuatro', 'quatro', ''), ('cinco', 'cinco', ''),
   ('seis', 'seis', ''), ('siete', 'sete', ''), ('ocho', 'oito', ''), ('nueve', 'nove', ''), ('diez', 'dez', ''),
   ('¿Cuántos? / ¿Cuántas?', 'Quantos? / Quantas?', ''),
  ]),
  ('u1l4', 'Família', 'Familia', [
   ('la madre / la mamá', 'a mãe', ''), ('el padre / el papá', 'o pai', ''), ('el hermano', 'o irmão', ''),
   ('la hermana', 'a irmã', ''), ('el hijo', 'o filho', ''), ('la hija', 'a filha', ''),
   ('el bebé', 'o bebê', 'No Chile também se ouve "la guagua" para bebê!'),
   ('la abuela', 'a avó', ''), ('el abuelo', 'o avô', ''),
   ('Esta es mi familia.', 'Esta é minha família.', ''),
   ('Te quiero.', 'Eu te amo. / Gosto muito de você.', '"Te quiero" é o carinhoso do dia a dia (família, amigos, casal). "Te amo" é mais intenso.'),
  ]),
 ]),
 ('u2', 'Español del día a día', 'Espanhol do dia a dia', [
  ('u2l1', 'Em casa', 'En casa', [
   ('la casa', 'a casa', ''),
   ('el departamento', 'o apartamento', 'Argentina, Uruguai e Chile dizem "departamento" (ou "depto"). "Piso" é da Espanha.'),
   ('la cocina', 'a cozinha', ''), ('el dormitorio / la pieza', 'o quarto', '"Pieza" é muito usado na Argentina, Uruguai e Chile.'),
   ('el baño', 'o banheiro', ''), ('el living', 'a sala de estar', 'No Cone Sul se diz "living" (ou "living comedor").'),
   ('la puerta', 'a porta', ''), ('la ventana', 'a janela', ''), ('la mesa', 'a mesa', ''),
   ('Estoy en casa.', 'Estou em casa.', ''),
  ]),
  ('u2l2', 'Comida', 'Comida', [
   ('el agua', 'a água', 'Agua é feminina, mas usa "el" por começar com "a" tônico: "el agua fría".'),
   ('el pan', 'o pão', ''), ('el arroz', 'o arroz', ''), ('los porotos', 'o feijão', 'No Cone Sul feijão é "porotos". "Frijoles" é do México.'),
   ('el pollo', 'o frango', 'Cuidado: "pollo" é frango, não "polvo" (que é "pulpo").'),
   ('el huevo', 'o ovo', ''), ('la fruta', 'a fruta', ''), ('el café', 'o café', ''), ('la leche', 'o leite', ''),
   ('Tengo hambre.', 'Estou com fome.', 'Em espanhol você "tem" fome e sede, igual ao português "ter fome".'),
   ('Tengo sed.', 'Estou com sede.', ''),
  ]),
  ('u2l3', 'Compras', 'De compras', [
   ('el negocio / la tienda', 'a loja', 'Na Argentina e no Uruguai se diz muito "negocio" para loja.'),
   ('¿Cuánto sale?', 'Quanto custa?', 'O jeito mais comum na Argentina/Uruguai. Também: "¿Cuánto cuesta?".'),
   ('Está barato.', 'Está barato.', ''), ('Está caro.', 'Está caro.', ''),
   ('Quiero este.', 'Eu quero este.', ''),
   ('¿Puedo pagar con tarjeta?', 'Posso pagar com cartão?', ''),
   ('en efectivo', 'em dinheiro (espécie)', 'Dinheiro no dia a dia: "plata" (Argentina/Uruguai) e "lucas" (Chile, mil pesos).'),
   ('la bolsa', 'a sacola', ''), ('el talle', 'o tamanho (de roupa)', 'Argentina/Uruguai: "talle". Chile: "talla".'),
   ('¡Gracias!', 'Obrigado(a)!', ''),
  ]),
 ]),
 ('u3', 'Saliendo por ahí', 'Saindo por aí', [
  ('u3l1', 'Direções', 'Direcciones', [
   ('Disculpe.', 'Com licença. / Desculpe.', '"Disculpe" (usted) para chamar a atenção de um desconhecido.'),
   ('¿Dónde está el baño?', 'Onde fica o banheiro?', ''),
   ('a la izquierda', 'à esquerda', ''), ('a la derecha', 'à direita', ''),
   ('derecho / todo recto', 'em frente / reto', 'No Cone Sul: "seguí derecho" (siga reto).'),
   ('cerca', 'perto', ''), ('lejos', 'longe', ''), ('la calle', 'a rua', ''),
   ('la cuadra', 'o quarteirão', 'Muito usado para dar direções: "a dos cuadras" (a dois quarteirões).'),
   ('Estoy perdido. / Estoy perdida.', 'Estou perdido. / Estou perdida.', ''),
  ]),
  ('u3l2', 'No restaurante', 'En el restaurante', [
   ('Una mesa para dos, por favor.', 'Uma mesa para dois, por favor.', ''),
   ('la carta / el menú', 'o cardápio', '"El menú" pode ser também o prato do dia com preço fixo.'),
   ('La carta, por favor.', 'O cardápio, por favor.', ''),
   ('el mozo / la moza', 'o garçom / a garçonete', 'Argentina e Uruguai: "mozo". Chile: "garzón".'),
   ('Quisiera un café.', 'Eu gostaria de um café.', ''),
   ('¿Me trae un poco de agua?', 'Pode me trazer um pouco de água?', 'Peça "agua de la canilla" (torneira) ou "agua con/sin gas".'),
   ('¡Está riquísimo!', 'Está delicioso!', '"Rico" = gostoso (comida). Não tem nada a ver com dinheiro aqui.'),
   ('La cuenta, por favor.', 'A conta, por favor.', ''),
  ]),
  ('u3l3', 'No aeroporto', 'En el aeropuerto', [
   ('el aeropuerto', 'o aeroporto', ''), ('el vuelo', 'o voo', ''), ('el pasaporte', 'o passaporte', 'Para brasileiros, no Mercosul basta o RG em bom estado.'),
   ('el pasaje', 'a passagem', 'Passagem de avião/ônibus: "pasaje". "Boleto" (Argentina) é o bilhete de trem/metrô.'),
   ('la puerta de embarque', 'o portão de embarque', ''), ('el equipaje', 'a bagagem', ''),
   ('Estoy en el aeropuerto.', 'Eu estou no aeroporto.', ''),
   ('¿Dónde está la puerta cinco?', 'Onde fica o portão cinco?', ''),
  ]),
 ]),
]

def build():
    src = json.load(open(os.path.join(ROOT, 'data', 'course.json')))
    levels = []
    for lv in src['levels']:
        l = {k: v for k, v in lv.items() if k != 'units'}
        l['id'] = 'es-' + lv['id']
        l['units'] = []
        levels.append(l)
    for uid, title, sub, lessons in U:
        unit = {'id': 'es-' + uid, 'title': title, 'subtitle': sub, 'lessons': []}
        for lid, t, tes, items in lessons:
            les = {'id': 'es-' + lid, 'title': t, 'titleEn': tes, 'island': None, 'items': []}
            for es, pt, note in items:
                it = {'en': es, 'pt': pt, 'pron': pron(es)}
                if note:
                    it['note'] = note
                les['items'].append(it)
            del les['island']
            unit['lessons'].append(les)
        levels[0]['units'].append(unit)
    out = {'version': 1, 'lang': 'es', 'levels': levels}
    os.makedirs(os.path.join(ROOT, 'data', 'es'), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'data', 'es', 'course.json'), 'w'), ensure_ascii=False, indent=1)
    print('course ok', sum(len(x['items']) for u in levels[0]['units'] for x in u['lessons']), 'itens')

if __name__ == '__main__':
    build()
