"""Posts de 11/12/2026.
Post 1 (FOTO ÚNICA, pedido da Luana em 11/12: "queria uma folha só pra esse post"): lista de compras da semana do Natal
(Minha rotina > Necessário para a semana, 21 a 27 de dezembro), retomado do P1 de 10/12. Frase + celular + foto numa tela só.
Foto natal_trufas_1 (nova, nunca usada). Layouts: T9 navy (foto larga atrás do celular) e N12 (foto inteira, celular no centro).
Uso: python3 d1211.py local|canvas [OUT]   (env P1V=1 Post 1)"""
import os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "local"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/d1211"
_argv = sys.argv
sys.argv = ["d1210.py", MODE, OUT]
exec(open('/home/claude/receitech-social/gerador/posts/d1210.py').read().split('\nif __name__ == "__main__"', 1)[0])
sys.argv = _argv
os.makedirs(OUT, exist_ok=True)

IMGS["TRF"] = "natal_trufas_1.jpg"
BLOBS["TRF"] = os.environ.get("BLOB_TRF", "/_blob/PENDENTE")
ALT_TRF = "Caixa vermelha aberta com seis trufas de chocolate decoradas, sobre toalha de Natal"
SERIF = "font-family: 'Instrument Serif', Georgia, serif"

F11 = {
    "1": ("Todas as encomendas de Natal numa lista de compras só.", "O Receitech soma os ingredientes da semana pra você."),
    "2": ("Encomendas de Natal anotadas?", "O Receitech monta a lista de compras da semana."),
    "3": ("A lista de compras do Natal já sai pronta.", "O Receitech soma o que cada encomenda da semana usa."),
}


def p1_t9(k):
    """T9 navy (ref. according to my calculations): frase grande em serifa itálica, linha menor embaixo,
    foto reta e larga, celular na frente no centro, cortado embaixo."""
    a, b = F11[k]
    inner = f'''<div style="position: absolute; left: 36px; right: 36px; top: 44px; text-align: center; color: #FFFFFF">
<div style="{SERIF}; font-style: italic; font-size: 50px; line-height: 1.0; letter-spacing: -0.5px; text-wrap: balance">{a}</div>
<div style="margin-top: 12px; {POP}; font-size: 18px; font-weight: 600; letter-spacing: -0.3px; text-wrap: balance">{b} 🎄</div></div>
<img src="{U("TRU")}" alt="{ALT_TRU}" style="position: absolute; left: 36px; top: 258px; width: 468px; height: 330px; object-fit: cover; object-position: 50% 30%; border-radius: 18px">
<div style="position: absolute; left: 50%; margin-left: -124px; top: 404px">{phone(lista_natal_screen(), 540)}</div>'''
    return box(NAVY, inner)


def p1_n12(k):
    """N12 (ref. my summer non-negotiables): foto inteira, título em cima (Poppins + serifa itálica), celular no centro."""
    a, b = F11[k]
    inner = f'''<img src="{U("TRF")}" alt="{ALT_TRF}" style="position: absolute; left: 0; top: 0; width: {PW}px; height: {PH}px; object-fit: cover; object-position: 50% 70%">
<div style="position: absolute; left: 0; right: 0; top: 0; height: 280px; background: linear-gradient(rgba(16,24,40,0.74), rgba(16,24,40,0.38) 70%, rgba(16,24,40,0))"></div>
<div style="position: absolute; left: 40px; right: 40px; top: 40px; text-align: center; color: #FFFFFF; text-wrap: balance">
<div style="{POP}; font-size: 28px; font-weight: 600; line-height: 1.12; letter-spacing: -1px">{a}</div>
<div style="margin-top: 8px; {SERIF}; font-style: italic; font-size: 32px; line-height: 1.04">{b}</div></div>
<div style="position: absolute; left: 50%; top: 262px; transform: translateX(-50%)">{phone(lista_natal_screen(), 600)}</div>'''
    return box(NAVY, inner)


SLIDES11P1 = [
    ("D11_P1_T9_1", "11/12 · P1 · A (T9, frase 1)", lambda: p1_t9("1")),
    ("D11_P1_T9_2", "11/12 · P1 · B (T9, frase 2)", lambda: p1_t9("2")),
    ("D11_P1_T9_3", "11/12 · P1 · C (T9, frase 3)", lambda: p1_t9("3")),
    ("D11_P1_N12_1", "11/12 · P1 · D (N12, frase 1)", lambda: p1_n12("1")),
]

if __name__ == "__main__":
    if os.environ.get("P1V"):
        emit(SLIDES11P1)
    print("ok", MODE, OUT)
