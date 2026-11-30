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


# ================= Post 2 · Repasse da maquininha (foto única, 18h) =================
IMGS["TORTA"] = "natal_tortaholandesa_1.png"
BLOBS["TORTA"] = os.environ.get("BLOB_TORTA", "/_blob/PENDENTE")
ALT_TORTA = "Torta holandesa inteira com cobertura de chocolate, biscoitos na lateral e uma cereja em cima"
# Venda no crédito em 27 de novembro: R$ 120,00; taxa 3,5% = 4,20; entra 115,80; repasse em 30 dias = 27 de dezembro.
assert round(120 * 0.035, 2) == 4.20 and round(120 - 4.20, 2) == 115.80


def venda_screen():
    back = svg('<path d="M15 5l-7 7 7 7"></path>', 22, DARK, 2.4)
    dots = svg('<circle cx="12" cy="5" r="1.4"></circle><circle cx="12" cy="12" r="1.4"></circle><circle cx="12" cy="19" r="1.4"></circle>', 22, DARK, 2)
    clock = svg('<circle cx="12" cy="12" r="9"></circle><path d="M12 7v5l3 2"></path>', 16, SEC, 2)
    pen = svg('<path d="M4 20h4L19 9l-4-4L4 16v4z"></path>', 16, "#98A2B3", 2)
    row = lambda a, b, bold=False: f'<div style="display: flex; justify-content: space-between; padding: 6px 0; font-size: 14px; {"font-weight: 700" if bold else ""}"><span style="color: {DARK if bold else SEC}">{a}</span><span>{b}</span></div>'
    thumb = f'<div style="width: 46px; height: 46px; border-radius: 12px; background: #F3EDE3; display: flex; align-items: center; justify-content: center; flex: none; overflow: hidden"><img src="{U("TORTA")}" alt="Torta holandesa" style="width: 44px; height: auto"></div>'
    return f'''<div style="width: 390px; height: 844px; background: #FFFFFF; {POP}; color: {DARK}; overflow: hidden; position: relative">
<div style="height: 54px"></div>
<div style="padding: 4px 16px 0; display: flex; align-items: center; gap: 10px">{back}<span style="flex: 1; font-size: 18px; font-weight: 600">Encomenda</span>{dots}</div>
<div style="padding: 16px 20px 0">
<div style="display: flex; align-items: center; gap: 8px"><span style="padding: 4px 10px; border-radius: 10px; background: #ECFDF3; color: {GREEN}; font-size: 12px; font-weight: 600">Pago</span><span style="display: flex; align-items: center; gap: 5px; padding: 4px 10px; border-radius: 10px; background: #F2F4F7; color: {SEC}; font-size: 12px; font-weight: 600">{clock}Repasse em 27 de dez</span></div>
<div style="margin-top: 14px; font-size: 22px; font-weight: 700; letter-spacing: -0.4px">Carla Mendes</div>
<div style="margin-top: 2px; font-size: 13px; color: {SEC}">Entrega em 24 de dezembro · Retirada</div>
<div style="margin-top: 16px; display: flex; align-items: center; gap: 12px; padding: 10px 0; border-top: 1px solid {DIV}; border-bottom: 1px solid {DIV}">{thumb}
<div style="flex: 1; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 15px; font-weight: 600">Torta holandesa</span><span style="font-size: 12px; color: {SEC}">1 unidade</span></div><span style="font-size: 15px; font-weight: 500">R$ 120,00</span></div>
<div style="margin-top: 18px; padding: 14px; border-radius: 14px; background: #F9FAFB; border: 1px solid {DIV}">
<div style="font-size: 11px; font-weight: 600; letter-spacing: 1.2px; color: #98A2B3">PAGAMENTO RECEBIDO</div>
<div style="margin-top: 6px; display: flex; justify-content: space-between; font-size: 15px; font-weight: 600"><span>R$ 120,00 · Crédito</span><span style="font-size: 13px; font-weight: 500; color: {SEC}">27/11/2026</span></div>
<div style="margin-top: 10px; display: flex; gap: 8px; font-size: 13px; line-height: 1.45; color: {DARK}"><span style="flex: none; margin-top: 2px">{clock}</span><span>Repasse em <b>27/12/2026</b>, pelo prazo da sua maquininha. Entra pra você <b>R$ 115,80</b>, sem a taxa de R$ 4,20.</span></div>
<div style="margin-top: 10px; font-size: 13px; font-weight: 600; color: {BLUE}">A data do repasse está errada? Corrigir ›</div>
</div>
<div style="margin-top: 20px; display: flex; align-items: center; justify-content: space-between"><span style="font-size: 17px; font-weight: 700">Pagamento</span>{pen}</div>
<div style="margin-top: 6px">
{row("Total dos produtos", "R$ 120,00")}
{row("Total da venda", "R$ 120,00", True)}
{row("Já recebido", "R$ 120,00")}
<div style="display: flex; justify-content: space-between; align-items: center; padding: 6px 0; font-size: 14px"><span style="color: {SEC}">Falta receber</span><span style="display: flex; align-items: center; gap: 8px">R$ 0,00<span style="padding: 2px 8px; border-radius: 8px; background: #ECFDF3; color: {GREEN}; font-size: 11px; font-weight: 600">Pago</span></span></div>
</div>
</div></div>'''


P2T = {
    "a": ("Vendeu no crédito?", "O Receitech mostra o dia em que o dinheiro entra pra você."),
    "b": ("Venda no cartão:", "o Receitech mostra quando o dinheiro entra e quanto sobra sem a taxa."),
    "c": ("O dinheiro do cartão entra quando?", "O Receitech mostra o dia de cada venda."),
}
P2SUB = "Você diz o prazo da sua maquininha uma vez. Cada venda no cartão mostra o dia do repasse e o valor sem a taxa."


def p2_t6(k):
    """T6 (ref. Esenciales): título em itálico em cima, celular no centro, recorte de comida encostado no celular; creme."""
    t1, t2 = P2T[k]
    inner = f'''<div style="position: absolute; left: 40px; right: 40px; top: 40px; text-align: center; {ITA}; color: {BLUE}; font-size: 40px; line-height: 1.05">{t1}</div>
<div style="position: absolute; left: 50px; right: 50px; top: {88 if len(t1) < 22 else 132}px; text-align: center; {POP}; color: {NAVY}; font-size: 19px; font-weight: 600; line-height: 1.25; text-wrap: balance">{t2}</div>
<div style="position: absolute; left: 50%; top: 214px; transform: translateX(-50%)">{phone(venda_screen(), 560)}</div>
<img src="{U("TORTA")}" alt="{ALT_TORTA}" style="position: absolute; left: 8px; bottom: 26px; width: 200px; height: auto; filter: drop-shadow(0 14px 18px rgba(16,24,40,0.25))">'''
    return box(CREAM, inner)


def p2_t9(k):
    """T9 (ref. according to my calculations): frase em serifa em cima, celular embaixo cortado; azul-claro."""
    t1, t2 = P2T[k]
    inner = f'''<div style="position: absolute; left: 44px; right: 44px; top: 44px; {POP}; font-size: 13px; font-weight: 600; color: {BLUE}">{t1}</div>
<div style="position: absolute; left: 44px; right: 44px; top: 70px; {SERIF}; color: {NAVY}; font-size: 40px; line-height: 1.06">{t2}</div>
<div style="position: absolute; left: 50%; top: 262px; transform: translateX(-50%)">{phone(venda_screen(), 600)}</div>
<img src="{U("TORTA")}" alt="{ALT_TORTA}" style="position: absolute; right: 6px; bottom: 22px; width: 190px; height: auto; filter: drop-shadow(0 14px 18px rgba(16,24,40,0.25))">'''
    return box(LBLUE, inner)


SLIDES29P2 = [
    ("D30_P2_T6a", "30/11 · P2 · 2.1 (T6, frase a)", lambda: p2_t6("a")),
    ("D30_P2_T6b", "30/11 · P2 · 2.2 (T6, frase b)", lambda: p2_t6("b")),
    ("D30_P2_T6c", "30/11 · P2 · 2.3 (T6, frase c)", lambda: p2_t6("c")),
    ("D30_P2_T9a", "30/11 · P2 · 2.4 (T9, frase a)", lambda: p2_t9("a")),
]


# ================= Post 2, rodada 2 · Ganhos x dinheiro na conta (ponte do Resumo) =================
# Luana (30/11): "não gostei do post 2, achei ruim" (repasse da maquininha). Tema trocado.
IMGS["TFOTO"] = "natal_tortaholandesa_1_foto.jpg"
BLOBS["TFOTO"] = os.environ.get("BLOB_TFOTO", "/_blob/PENDENTE")
ALT_TFOTO = "Torta holandesa inteira com cobertura de chocolate, biscoitos na lateral e uma cereja em cima"
# novembro: ganhos 3.000 + sinal 400 - a receber 1.300 - parcelas 300 - ingredientes 200 = dinheiro 1.600
PONTE = [("Ganhos", 3000, "end"), ("Sinal recebido", 400, "+"), ("A receber", -1300, "-"), ("Parcelas", -300, "-"), ("Ingredientes", -200, "-"), ("Dinheiro", 1600, "end")]
assert 3000 + 400 - 1300 - 300 - 200 == 1600
RED2 = "#F04438"


def ponte_screen():
    chevl = svg('<path d="M15 5l-7 7 7 7"></path>', 18, DARK, 2.4)
    chevr = svg('<path d="M9 5l7 7-7 7"></path>', 18, DARK, 2.4)
    top, H = 3400, 170  # escala: R$ 3.400 = 170 px
    y = lambda v: H - v * H / top
    bars, run = [], 0
    for name, v, kind in PONTE:
        if kind == "end":
            a, b, col = 0, v, BLUE
            run = v
        else:
            a, b = run, run + v
            run = b
            col = GREEN if v > 0 else RED2
        lo, hi = min(a, b), max(a, b)
        val = (f"R$ {abs(v):,.0f}".replace(",", ".")) if kind == "end" else (("+ " if v > 0 else "− ") + f"R$ {abs(v):,.0f}".replace(",", "."))
        lab = name.replace(" ", "<br>")
        bars.append(f'''<div style="position: relative; width: 52px; height: {H}px">
<div style="position: absolute; left: 6px; right: 6px; top: {y(hi):.0f}px; height: {max(4, (hi - lo) * H / top):.0f}px; border-radius: 6px; background: {col}"></div>
<div style="position: absolute; left: -6px; right: -6px; top: {y(hi) - 20:.0f}px; text-align: center; font-size: 11px; font-weight: 700; color: {col if kind != "end" else DARK}; white-space: nowrap">{val}</div>
<div style="position: absolute; left: -14px; right: -14px; top: {H + 8}px; text-align: center; font-size: 10px; line-height: 1.2; font-weight: {700 if kind == "end" else 500}; color: {DARK if kind == "end" else SEC}">{lab}</div></div>''')
    card = lambda t, v, bg: f'<div style="flex: 1; padding: 12px; border-radius: 14px; background: {bg}"><div style="font-size: 12px; color: {SEC}; line-height: 1.3">{t}</div><div style="margin-top: 4px; font-size: 22px; font-weight: 700; letter-spacing: -0.5px">{v}</div></div>'
    return f'''<div style="width: 390px; height: 844px; background: #FFFFFF; {POP}; color: {DARK}; overflow: hidden; position: relative">
<div style="height: 54px"></div>
<div style="padding: 4px 20px 0; display: flex; gap: 22px; font-size: 17px"><span style="font-weight: 700; border-bottom: 2px solid {DARK}; padding-bottom: 6px">Resumo</span><span style="color: #98A2B3; font-weight: 500">Lucro</span><span style="color: #98A2B3; font-weight: 500">Caixa</span></div>
<div style="padding: 16px 20px 0">
<div style="display: flex; align-items: center; justify-content: center; gap: 14px; font-size: 15px; font-weight: 600">{chevl}<span>Novembro</span>{chevr}</div>
<div style="margin-top: 16px; display: flex; gap: 10px">{card("Ganhos do negócio", "R$ 3.000", LBLUE)}{card("Dinheiro que de fato entrou", "R$ 1.600", "#F2F4F7")}</div>
<div style="margin-top: 22px; font-size: 18px; font-weight: 700; line-height: 1.25">Por que os dois números são diferentes</div>
<div style="margin-top: 34px; display: flex; justify-content: space-between; padding: 0 4px; border-bottom: 1px solid {DIV}">{"".join(bars)}</div>
</div></div>'''


P3T = {
    "a": ("Os ganhos de novembro dizem R$ 3.000. A conta diz R$ 1.600.", "O Receitech mostra, em reais, o que separa um número do outro."),
    "b": ("Por que o dinheiro na conta não bate com o que o negócio ganhou?", "O Receitech mostra, em reais."),
    "c": ("Ganhou R$ 3.000 e só entrou R$ 1.600 na conta?", "O Receitech mostra onde está a diferença."),
}


def p3_n10(k):
    """N10 (ref. 5 subtle ways): azul, serifa grande em cima à esquerda, frase menor alinhada à direita; foto reta pequena no canto + celular."""
    t1, t2 = P3T[k]
    inner = f'''<div style="position: absolute; left: 40px; right: 196px; top: 38px; {SERIF}; color: #FFFFFF; font-size: 38px; line-height: 1.05">{t1}</div>
<img src="{U("TFOTO")}" alt="{ALT_TFOTO}" style="position: absolute; right: 36px; top: 40px; width: 140px; height: 140px; object-fit: cover; border-radius: 16px">
<div style="position: absolute; left: 150px; right: 36px; top: 206px; text-align: right; {POP}; color: #EBF5FF; font-size: 15px; font-weight: 500; line-height: 1.35">{t2}</div>
<div style="position: absolute; left: 50%; top: 266px; transform: translateX(-50%)">{phone(ponte_screen(), 700)}</div>'''
    return box(BLUE, inner)


def p3_t9(k):
    """T9 (ref. according to my calculations): frase em serifa em cima, foto reta pequena ao lado, celular embaixo cortado; céu."""
    t1, t2 = P3T[k]
    inner = f'''<div style="position: absolute; left: 40px; right: 200px; top: 40px; {SERIF}; color: {NAVY}; font-size: 36px; line-height: 1.06">{t1}</div>
<div style="position: absolute; left: 40px; right: 200px; top: 214px; {POP}; color: {NAVY}; font-size: 15px; font-weight: 500; line-height: 1.35">{t2}</div>
<img src="{U("TFOTO")}" alt="{ALT_TFOTO}" style="position: absolute; right: 36px; top: 44px; width: 150px; height: 150px; object-fit: cover; border-radius: 16px">
<div style="position: absolute; left: 50%; top: 266px; transform: translateX(-50%)">{phone(ponte_screen(), 700)}</div>'''
    return box(SKY, inner)


SLIDES30P2B = [
    ("D30_P2_N10a", "30/11 · P2 · 2.5 (N10, frase a)", lambda: p3_n10("a")),
    ("D30_P2_N10b", "30/11 · P2 · 2.6 (N10, frase b)", lambda: p3_n10("b")),
    ("D30_P2_N10c", "30/11 · P2 · 2.7 (N10, frase c)", lambda: p3_n10("c")),
    ("D30_P2_T9b", "30/11 · P2 · 2.8 (T9, frase a)", lambda: p3_t9("a")),
]

if __name__ == "__main__":
    if os.environ.get("P1V"):
        emit(SLIDES29P1)
    if os.environ.get("P2V"):
        emit(SLIDES29P2)
    if os.environ.get("P3V"):
        emit(SLIDES30P2B)
    print("ok", MODE, OUT)
