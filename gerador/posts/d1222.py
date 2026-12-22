"""Posts de 22/12/2026.
Post 1 (CARROSSEL, 2 telas): entregas da véspera de Natal (Minha rotina > Entregas, "Hoje", 24 de dezembro).
A lista de compras da semana do Natal (10 a 21/12, sem resposta) foi descartada: a semana já começou.
Calendário de entregas saiu em 13/11 (T2 creme, mês inteiro); ângulo novo = o dia 24, tela "Minha rotina".
Layouts: T8 navy (frase pesada branca + foto reta embaixo; vizinho no feed real é o T2 creme de serifa) e N8 céu (nunca postado).
Fotos nunca postadas: natal_trufas_1 (tela 1), miniaturas natal_tortaholandesa_2, natal_cesta_1, salg_risole_1, natal_tronco_1.
Buffer fora do ar; Chrome com 2 navegadores e nenhum escolhido (só banco de fotos).
Uso: python3 d1222.py local|canvas [OUT]   (env P1V=1 Post 1)"""
import os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "local"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/d1222"
_argv = sys.argv
sys.argv = ["d1218.py", MODE, OUT]
exec(open('/home/claude/receitech-social/gerador/posts/d1218.py').read().split('\nif __name__ == "__main__"', 1)[0])
sys.argv = _argv
os.makedirs(OUT, exist_ok=True)

for k, f in {"TH2": "natal_tortaholandesa_2.jpg", "CES": "natal_cesta_1.jpg", "RIS": "salg_risole_1.jpg",
             "TRO": "natal_tronco_1.jpg", "TRF": "natal_trufas_1.jpg", "TRU": "natal_trufas_1_caixa.jpg"}.items():
    IMGS[k] = f
    BLOBS[k] = os.environ.get("BLOB_" + k, BLOBS.get(k, "/_blob/PENDENTE"))
ITA22 = "font-family: 'Instrument Serif', Georgia, serif; font-style: italic"

F22 = {
    "1": ("Véspera de Natal cheia de entregas?", "O Receitech mostra cada uma na ordem do horário."),
    "2": ("Todas as entregas do dia 24 de dezembro numa tela só.", "O Receitech mostra horário, cliente e pedido."),
    "3": ("Nenhuma encomenda de Natal esquecida.", "O Receitech lista as entregas de cada dia por horário."),
}
S2 = "Cada entrega do dia na ordem do horário. E o que é retirada ou delivery."

ENTREGAS = [  # quinta, 24 de dezembro
    ("TRU", "8h", "Marina", "42 trufas de Natal", "Delivery", True),
    ("TH2", "9h30", "Cláudia", "Torta holandesa", "Retirada", False),
    ("CES", "11h", "Paulo", "Cesta de Natal", "Delivery", False),
    ("RIS", "15h", "Renata", "50 risoles", "Retirada", False),
    ("TRO", "17h", "Bia", "Rocambole de Natal", "Delivery", False),
]


def status_bar():
    return '<div style="height: 54px"></div>'


def home_ind():
    return f'<div style="position: absolute; left: 0; right: 0; bottom: 8px; display: flex; justify-content: center"><div style="width: 134px; height: 5px; border-radius: 3px; background: {DARK}"></div></div>'


def thumb(k, size=48, r=12):
    return f'<img src="{U(k)}" alt="" style="flex: none; width: {size}px; height: {size}px; border-radius: {r}px; object-fit: cover">'


def chip(t, bg="#F2F4F7", fg=SEC):
    return f'<span style="background: {bg}; color: {fg}; font-size: 11px; font-weight: 600; padding: 3px 9px; border-radius: 20px; white-space: nowrap">{t}</span>'


def card24(k, hora, cliente, item, tipo, entregue):
    ok = chip("Entregue", "#ECFDF3", GREEN) if entregue else ""
    return f'''<div style="display: flex; gap: 12px; align-items: center; padding: 11px 0; border-bottom: 1px solid {DIV}">
{thumb(k, 52)}
<div style="flex: 1; display: flex; flex-direction: column; gap: 3px"><span style="font-size: 15px; font-weight: 600">{hora} · {cliente}</span><span style="font-size: 13px; color: {SEC}">{item}</span></div>
<div style="display: flex; flex-direction: column; align-items: flex-end; gap: 5px">{chip(tipo)}{ok}</div></div>'''


def rotina24_screen():
    nav = "".join(f'<span style="font-size: 11px; font-weight: {700 if n == "Rotina" else 500}; color: {BLUE if n == "Rotina" else SEC}">{n}</span>' for n in ["Vendas", "Rotina", "Finanças", "Produtos", "Perfil"])
    arrow = svg('<path d="M5 12h14M13 6l6 6-6 6"></path>', 15, BLUE, 2.4)
    cl = svg('<path d="M15 5l-7 7 7 7"></path>', 16, DARK, 2.4)
    cr = svg('<path d="M9 5l7 7-7 7"></path>', 16, DARK, 2.4)
    cards = "".join(card24(*e) for e in ENTREGAS)
    week = [("SEG 21", "3", ["9h · Pavê de chocolate", "14h · 100 brigadeiros"]),
            ("TER 22", "4", ["10h · Bolo de Natal", "16h · 30 esfihas"])]
    rows = "".join(f'''<div style="display: flex; gap: 14px; padding: 10px 0; border-bottom: 1px solid {DIV}">
<div style="width: 58px; display: flex; flex-direction: column; align-items: flex-start; gap: 4px"><span style="font-size: 12px; font-weight: 700; color: {SEC}">{d}</span>{chip(n, LBLUE, BLUE)}</div>
<div style="display: flex; flex-direction: column; gap: 3px; font-size: 13px">{"".join(f"<span>{x}</span>" for x in its)}</div></div>''' for d, n, its in week)
    assert len(ENTREGAS) == 5
    return f'''<div style="width: 390px; height: 844px; background: #FFFFFF; {POP}; color: {DARK}; overflow: hidden; position: relative">
{status_bar()}
<div style="padding: 4px 20px 0"><span style="font-size: 24px; font-weight: 700; letter-spacing: -0.5px">Minha rotina</span></div>
<div style="padding: 22px 20px 0">
<div style="display: flex; align-items: center; justify-content: space-between"><span style="font-size: 18px; font-weight: 600">Entregas</span><span style="display: flex; align-items: center; gap: 4px; font-size: 13px; font-weight: 600; color: {BLUE}">Ver agenda {arrow}</span></div>
<div style="display: flex; align-items: center; gap: 8px; margin-top: 6px"><span style="font-size: 13px; color: {SEC}">Hoje</span>{chip("5 ENTREGAS", LBLUE, BLUE)}</div>
<div style="margin-top: 4px">{cards}</div></div>
<div style="padding: 26px 20px 0">
<div style="display: flex; align-items: center; justify-content: space-between"><span style="font-size: 13px; font-weight: 700; letter-spacing: 1px; color: {SEC}">ESTA SEMANA</span><span style="display: flex; gap: 18px">{cl}{cr}</span></div>
{rows}</div>
<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 74px; border-top: 1px solid {DIV}; background: #FFFFFF; display: flex; justify-content: space-around; align-items: flex-start; padding-top: 14px; box-sizing: border-box">{nav}</div>
{home_ind()}
</div>'''


def p1_t8(k):
    """T8 navy (ref. what you get as a client): frase pesada branca em cima à esquerda, foto reta embaixo."""
    a, b = F22[k]
    inner = f'''<div style="position: absolute; left: 44px; right: 50px; top: 62px; color: #FFFFFF; {HVY}; font-weight: 800">
<div style="font-size: 38px; line-height: 1.04; letter-spacing: -1.4px; text-wrap: balance">{a} 🎄</div>
<div style="margin-top: 16px; color: #CFE2FF; font-size: 22px; line-height: 1.18; letter-spacing: -0.6px; text-wrap: balance">{b}</div></div>
<img src="{U("TRF")}" alt="Caixa vermelha aberta com seis trufas de chocolate decoradas" style="position: absolute; left: 44px; top: 342px; width: 452px; height: 330px; object-fit: cover; object-position: 50% 58%; border-radius: 16px">'''
    return box(NAVY, inner)


def p1_n8(k):
    """N8 céu (ref. summer want list): frase em cima, foto no meio, 'natal' grande em serifa itálica embaixo."""
    a, b = F22[k]
    inner = f'''<div style="position: absolute; left: 40px; right: 40px; top: 34px; text-align: center; color: #FFFFFF; font-size: 21px; font-weight: 600; line-height: 1.22; letter-spacing: -0.3px; text-wrap: balance">{a} {b}</div>
<img src="{U("TRF")}" alt="Caixa vermelha aberta com seis trufas de chocolate decoradas" style="position: absolute; left: 100px; top: 136px; width: 340px; height: 420px; object-fit: cover; object-position: 50% 60%">
<div style="position: absolute; left: 0; right: 0; bottom: 84px; text-align: center; {ITA22}; color: #FFFFFF; font-size: 104px; line-height: 1">natal</div>
<div style="position: absolute; left: 54px; right: 54px; bottom: 40px; display: flex; justify-content: space-between; color: #FFFFFF; font-size: 30px; font-weight: 600; letter-spacing: -1px"><span>entregas</span><span>24 de dezembro</span></div>'''
    return box("#8DB8FF", inner)


def p1_s2():
    inner = f'''<div style="position: absolute; left: 44px; right: 44px; top: 48px; color: {NAVY}; {HVY}; font-weight: 800; font-size: 31px; line-height: 1.1; letter-spacing: -1.2px; text-wrap: balance">{S2}</div>
<div style="position: absolute; left: 50%; margin-left: -130px; top: 184px">{phone(rotina24_screen(), 560)}</div>
<img src="{U("LOGOB")}" alt="receitech" style="position: absolute; right: 28px; bottom: 24px; height: 22px; width: auto">'''
    return box("#EBF5FF", inner)


SLIDES22P1 = [
    ("D1222_P1_11", "22/12 · P1 · 1.1 (T8 navy, frase 1)", lambda: p1_t8("1")),
    ("D1222_P1_12", "22/12 · P1 · 1.2 (T8 navy, frase 2)", lambda: p1_t8("2")),
    ("D1222_P1_13", "22/12 · P1 · 1.3 (T8 navy, frase 3)", lambda: p1_t8("3")),
    ("D1222_P1_14", "22/12 · P1 · 1.4 (N8 céu, frase 1)", lambda: p1_n8("1")),
    ("D1222_P1_S2", "22/12 · P1 · tela 2 (Minha rotina, entregas de 24 de dezembro)", p1_s2),
]

if __name__ == "__main__":
    if os.environ.get("P1V"):
        emit(SLIDES22P1)
    print("ok", MODE, OUT)
