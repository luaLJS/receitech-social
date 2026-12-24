"""Posts de 24/12/2026.
Post 1 (CARROSSEL, 2 telas): entregas do dia 31 de dezembro (Ano Novo), Minha rotina > Entregas.
O tema das entregas da véspera de Natal (22 e 23/12, sem resposta) expirou: hoje já é dia 24.
Mesmos layouts de d1222.py (T8 navy e N8 céu, nenhum dos dois perto do T2 creme de 09/12 no feed real), adaptados pro Ano Novo.
Fotos nunca postadas: natal_trufas_1_caixa (tela 1, recorte só da caixa, sem toalha de Natal), miniaturas natal_tortaholandesa_2,
salg_minipizza_1, salg_risole_1, salg_empada_1.
Buffer fora do ar (tools não carregam); Chrome conectado.
Uso: P1V=1 python3 d1224.py local|canvas [OUT]"""
import os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "local"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/d1224"
_argv = sys.argv
sys.argv = ["d1222.py", MODE, OUT]
exec(open('/home/claude/receitech-social/gerador/posts/d1222.py').read().split('\nif __name__ == "__main__"', 1)[0])
sys.argv = _argv
os.makedirs(OUT, exist_ok=True)

for k, f in {"MPZ": "salg_minipizza_1.jpg", "EMP": "salg_empada_1.jpg"}.items():
    IMGS[k] = f
    BLOBS[k] = os.environ.get("BLOB_" + k, BLOBS.get(k, "/_blob/PENDENTE"))

F24 = {
    "1": ("Réveillon cheio de encomendas?", "O Receitech mostra cada entrega do dia 31 na ordem do horário."),
    "2": ("Todas as entregas do dia 31 de dezembro numa tela só.", "O Receitech mostra horário, cliente e pedido."),
    "3": ("Nenhuma encomenda de Ano Novo esquecida.", "O Receitech lista as entregas de cada dia por horário."),
}
F22.clear(); F22.update(F24)

ENTREGAS[:] = [  # quinta, 31 de dezembro
    ("TRU", "8h", "Marina", "42 trufas", "Delivery", True),
    ("TH2", "9h30", "Cláudia", "Torta holandesa", "Retirada", False),
    ("MPZ", "11h", "Paulo", "60 mini pizzas", "Delivery", False),
    ("RIS", "15h", "Renata", "50 risoles", "Retirada", False),
    ("EMP", "17h", "Bia", "40 empadinhas", "Delivery", False),
]

_src_screen = rotina24_screen
def rotina31_screen():
    h = _src_screen()
    h = h.replace("SEG 21", "SEG 28").replace("TER 22", "TER 29").replace("10h · Bolo de Natal", "10h · Torta de limão")
    assert "Natal" not in h
    return h
rotina24_screen = rotina31_screen

_t8, _n8 = p1_t8, p1_n8
def p1_t8_an(k):
    h = _t8(k).replace(" 🎄</div>", " 🥂</div>").replace('src="' + U("TRF") + '"', 'src="' + U("TRU") + '"')
    h = h.replace("object-position: 50% 58%", "object-position: 50% 52%").replace(
        "Caixa vermelha aberta com seis trufas de chocolate decoradas", "Caixa vermelha aberta com seis trufas de chocolate decoradas")
    return h
def p1_n8_an(k):
    h = _n8(k).replace('src="' + U("TRF") + '"', 'src="' + U("TRU") + '"').replace("object-position: 50% 60%", "object-position: 50% 50%")
    h = h.replace(">natal</div>", ">ano novo</div>").replace("font-size: 104px; line-height: 1\">", "font-size: 96px; line-height: 1\">")
    h = h.replace("<span>24 de dezembro</span>", "<span>31 de dezembro</span>")
    return h

SLIDES24P1 = [
    ("D1224_P1_11", "24/12 · P1 · 1.1 (T8 navy, frase 1)", lambda: p1_t8_an("1")),
    ("D1224_P1_12", "24/12 · P1 · 1.2 (T8 navy, frase 2)", lambda: p1_t8_an("2")),
    ("D1224_P1_13", "24/12 · P1 · 1.3 (T8 navy, frase 3)", lambda: p1_t8_an("3")),
    ("D1224_P1_14", "24/12 · P1 · 1.4 (N8 céu, frase 1)", lambda: p1_n8_an("1")),
    ("D1224_P1_S2", "24/12 · P1 · tela 2 (Minha rotina, entregas de 31 de dezembro)", p1_s2),
]

if __name__ == "__main__":
    if os.environ.get("P1V"):
        emit(SLIDES24P1)
    print("ok", MODE, OUT)
