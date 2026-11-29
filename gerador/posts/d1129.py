"""Posts de 29/11/2026.
Post 1 (carrossel): onde o ingrediente sai mais barato (retomado de 27 e 28/11, sem resposta),
foto nova doce_moussemaracuja_1 (potes de mousse de maracujá; Google Imagens pelo Chrome, 29/11).
Uso: python3 d1129.py local|canvas [OUT]   (env P1V=1 rodada 1 do Post 1)"""
import os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "local"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/d1129"
_argv = sys.argv
sys.argv = ["d1127.py", MODE, OUT]
exec(open('/home/claude/receitech-social/gerador/posts/d1127.py').read().split('\nif __name__ == "__main__"', 1)[0])
sys.argv = _argv
os.makedirs(OUT, exist_ok=True)

IMGS["MOU"] = "doce_moussemaracuja_1.jpg"
BLOBS["MOU"] = os.environ.get("BLOB_MOU", "/_blob/PENDENTE")
ALT_MOU = "Potes de mousse de maracujá com sementes por cima, prontos pra vender"

# Mousse de maracujá: 2 latas por receita (rende 10 potes). 2 x 5,49 = 10,98.
assert round(2 * 5.49, 2) == 10.98


def insumo_screen29():
    html = insumo_screen()
    old_thumb = html[html.index('<div style="width: 44px; height: 44px'):html.index('<div style="flex: 1; display: flex; flex-direction: column; gap: 3px"><span style="font-size: 14px; font-weight: 600">Doce de leite')]
    thumb = (f'<div style="width: 44px; height: 44px; border-radius: 12px; overflow: hidden; position: relative; flex: none">'
             f'<img src="{U("MOU")}" alt="Mousse de maracujá" style="position: absolute; left: -62px; top: -64px; width: 150px; height: 150px"></div>\n')
    html = html.replace(old_thumb, thumb)
    html = html.replace("Doce de leite de pote", "Mousse de maracujá · rende 10 potes")
    html = html.replace("Usa 6 latas · R$ 32,94 do custo", "Usa 2 latas · R$ 10,98 do custo")
    return html


P1T = {
    "a": "O Receitech mostra em qual mercado o seu leite condensado sai mais barato.",
    "b": "Leite condensado mais barato? O Receitech mostra em qual mercado.",
    "c": "Anotou a compra do mercado? O Receitech mostra onde cada ingrediente sai mais barato.",
}


def p1_n7_29(k, size=41):
    inner = f'''<img src="{U("MOU")}" alt="{ALT_MOU}" style="position: absolute; left: -100px; top: 0; width: 720px; height: 720px; object-fit: cover">
<div style="position: absolute; left: 70px; right: 70px; top: 46px; height: 300px; background: #FBF8F2; border-radius: 6px; box-shadow: 0 14px 30px rgba(16,24,40,0.28)">
{rings(6, 30, 44)}
<div style="position: absolute; left: 34px; right: 26px; top: 0; bottom: 0; display: flex; align-items: center; justify-content: center; text-align: center; {SERIF}; color: {BLUE}; font-size: {size}px; line-height: 1.12">{P1T[k]}</div></div>'''
    return box(NAVY, inner)


def p1_t7_29(k):
    inner = f'''<div style="position: absolute; left: 44px; top: 40px; {POP}; font-size: 12px; font-weight: 600; letter-spacing: 3px; color: {BLUE}">RECEITECH</div>
<div style="position: absolute; left: 44px; right: 44px; top: 72px; {POP}; color: {NAVY}; font-size: 33px; font-weight: 700; line-height: 1.12; letter-spacing: -1.1px">{P1T[k]}</div>
<img src="{U("MOU")}" alt="{ALT_MOU}" style="position: absolute; right: 40px; bottom: 40px; width: 330px; height: 380px; object-fit: cover; object-position: 60% 80%; border-radius: 16px">'''
    return box(CREAM, inner)


def p1_s2_29():
    inner = f'''<div style="position: absolute; left: 44px; right: 44px; top: 46px; color: {NAVY}; font-size: 27px; font-weight: 600; line-height: 1.16; letter-spacing: -0.8px; text-wrap: balance">{P1S2}</div>
<div style="position: absolute; left: 50%; top: 178px; transform: translateX(-50%)">{phone(insumo_screen29(), 510)}</div>
<img src="{U("LOGOB")}" alt="receitech" style="position: absolute; right: 44px; bottom: 26px; height: 20px; width: auto">'''
    return box(CREAM, inner)


SLIDES29P1 = [
    ("D29_P1_T1a", "29/11 · P1 · 1.1 (N7, frase a)", lambda: p1_n7_29("a")),
    ("D29_P1_T1b", "29/11 · P1 · 1.2 (N7, frase b)", lambda: p1_n7_29("b", 42)),
    ("D29_P1_T1c", "29/11 · P1 · 1.3 (N7, frase c)", lambda: p1_n7_29("c", 37)),
    ("D29_P1_T1t7", "29/11 · P1 · 1.4 (T7, frase a)", lambda: p1_t7_29("a")),
    ("D29_P1_S2", "29/11 · P1 · tela 2 (leite condensado: onde está mais barato)", p1_s2_29),
]

if __name__ == "__main__":
    if os.environ.get("P1V"):
        emit(SLIDES29P1)
    print("ok", MODE, OUT)
