"""Posts de 01/12/2026.
Post 1 (carrossel, 2 telas): lucro mês a mês (aba Lucro, gráfico "Ao longo do tempo" no Ano),
foto nova doce_copofelicidade_1 (copos da felicidade; Google Imagens pelo Chrome, 01/12).
Post 2 (foto única): ganhos x dinheiro na conta (retomado do P2 de 30/11, sem resposta) -> funções de d1129.
Uso: python3 d1201.py local|canvas [OUT]   (env P1V=1 rodada 1 do Post 1; P2V=1 Post 2)"""
import os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "local"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/d1201"
_argv = sys.argv
sys.argv = ["d1129.py", MODE, OUT]
exec(open('/home/claude/receitech-social/gerador/posts/d1129.py').read().split('\nif __name__ == "__main__"', 1)[0])
sys.argv = _argv
os.makedirs(OUT, exist_ok=True)

IMGS["COPO"] = "doce_copofelicidade_1.jpg"
BLOBS["COPO"] = os.environ.get("BLOB_COPO", "/_blob/PENDENTE")
ALT_COPO = "Copos da felicidade com camadas de creme, brigadeiro, brownie e morango"
BLOBS["TFOTO"] = os.environ.get("BLOB_TFOTO", "/_blob/06de7823a74f5c15550a933b8b3ff0b5")
LB = "#EBF5FF"
SERC = "font-family: 'Libre Caslon Text', Georgia, serif"

# Lucro de cada mês de 2026 (depois do salário). Fevereiro com prejuízo. Dezembro = até hoje (dia 1).
MESES = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
LUCRO = [820, -300, 640, 910, 1380, 1050, 760, 980, 1120, 1460, 2140, 90]
ANO = sum(LUCRO)
assert ANO == 11050
brl = lambda v: f"R$ {abs(v):,.0f}".replace(",", ".")
PREJ = "#D68680"


def lucro_ano_screen():
    chevl = svg('<path d="M15 5l-7 7 7 7"></path>', 18, DARK, 2.4)
    chevr = svg('<path d="M9 5l7 7-7 7"></path>', 18, "#D0D5DD", 2.4)
    down = svg('<path d="M6 9l6 6 6-6"></path>', 16, BLUE, 2.4)
    H, top = 190, 2200
    zero = H  # linha do zero; prejuízo desce abaixo dela
    neg_h = 62
    bars = []
    for i, (m, v) in enumerate(zip(MESES, LUCRO)):
        if v >= 0:
            h = max(3, v * H / top)
            col = BLUE if m in ("Nov", "Dez") else "#B9D4FC"
            bar = f'<div style="position: absolute; left: 4px; right: 4px; top: {zero - h:.0f}px; height: {h:.0f}px; border-radius: 5px 5px 2px 2px; background: {col}"></div>'
        else:
            h = abs(v) * H / top
            bar = f'<div style="position: absolute; left: 4px; right: 4px; top: {zero}px; height: {h:.0f}px; border-radius: 2px 2px 5px 5px; background: {PREJ}"></div>'
        lab_col = DARK if m in ("Nov", "Dez") else SEC
        lab_w = 700 if m in ("Nov", "Dez") else 500
        extra = ""
        if m == "Dez":
            extra = f'<div style="position: absolute; left: -14px; right: -14px; top: {zero - 22}px; text-align: center; font-size: 10px; font-weight: 700; color: {BLUE}; white-space: nowrap">{brl(v)}</div>'
        if v < 0:
            extra = f'<div style="position: absolute; left: -16px; right: -16px; top: {zero + h + 4:.0f}px; text-align: center; font-size: 10px; line-height: 1.15; font-weight: 700; color: #B42318; white-space: nowrap">{brl(v)} de<br>prejuízo</div>'
        sub = f'<div style="font-size: 9px; color: {SEC}; margin-top: 1px">até hoje</div>' if m == "Dez" else ""
        bars.append(f'''<div style="position: relative; width: 28px; height: {zero + neg_h}px">{bar}{extra}
<div style="position: absolute; left: -6px; right: -6px; top: {zero + neg_h + 6}px; text-align: center; font-size: 11px; font-weight: {lab_w}; color: {lab_col}">{m}{sub}</div></div>''')
    # balão do toque em novembro
    nov_h = 2140 * H / top
    tip = f'''<div style="position: absolute; right: 30px; top: {zero - nov_h - 64:.0f}px; padding: 8px 12px; border-radius: 12px; background: {DARK}; color: #FFFFFF; box-shadow: 0 6px 16px rgba(16,24,40,0.22)">
<div style="font-size: 11px; color: #D0D5DD">Novembro</div><div style="font-size: 15px; font-weight: 700">{brl(2140)} de lucro</div></div>'''
    return f'''<div style="width: 390px; height: 844px; background: #FFFFFF; {POP}; color: {DARK}; overflow: hidden; position: relative">
<div style="height: 54px"></div>
<div style="padding: 4px 20px 0; display: flex; gap: 22px; font-size: 17px"><span style="color: #98A2B3; font-weight: 500">Resumo</span><span style="font-weight: 700; border-bottom: 2px solid {DARK}; padding-bottom: 6px">Lucro</span><span style="color: #98A2B3; font-weight: 500">Caixa</span></div>
<div style="padding: 16px 20px 0">
<div style="display: flex; align-items: center; justify-content: center; gap: 14px; font-size: 15px; font-weight: 600">{chevl}<span>2026</span>{chevr}</div>
<div style="margin-top: 18px; font-size: 12px; font-weight: 600; letter-spacing: 1.2px; color: #98A2B3">LUCRO DE 2026</div>
<div style="margin-top: 4px; font-size: 34px; font-weight: 700; letter-spacing: -1px">{brl(ANO)}</div>
<div style="margin-top: 2px; font-size: 13px; color: {SEC}">De janeiro até hoje, depois do seu salário.</div>
<div style="margin-top: 26px; display: flex; align-items: center; justify-content: space-between"><span style="font-size: 18px; font-weight: 700">Ao longo do tempo</span>
<span style="display: flex; align-items: center; gap: 4px; padding: 6px 12px; border-radius: 20px; background: {LB}; color: {BLUE}; font-size: 14px; font-weight: 600">Lucro {down}</span></div>
<div style="position: relative; margin-top: 84px; display: flex; justify-content: space-between; padding: 0 2px">
<div style="position: absolute; left: 0; right: 0; top: {zero}px; height: 1px; background: {DIV}"></div>
{"".join(bars)}{tip}</div>
<div style="margin-top: 40px; font-size: 13px; color: {SEC}">Toque numa barra pra ver o valor do mês.</div>
</div></div>'''


P1T = {
    "a": ("Qual foi o seu melhor mês de 2026?", "O Receitech mostra o lucro de cada um."),
    "b": ("O Receitech mostra o seu lucro mês a mês.", "Dá pra ver qual mês rendeu mais."),
    "c": ("Lucro de janeiro a dezembro,", "num gráfico só. No Receitech."),
}
P1S2 = "Cada barra é o lucro de um mês. Toque numa barra e veja quanto sobrou."


def arrow():
    return '<svg width="150" height="40" viewBox="0 0 190 48" aria-hidden="true"><path d="M6 27 C 50 22, 104 30, 168 23" fill="none" stroke="#3D86F7" stroke-width="5" stroke-linecap="round"></path><path d="M144 8 C 156 14, 166 19, 180 23 C 166 28, 156 34, 146 41" fill="none" stroke="#3D86F7" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"></path></svg>'


def p1_t2(k, size=33):
    """T2 (ref. The Symple Method): creme, serifa centralizada, foto reta no meio, seta desenhada."""
    t1, t2 = P1T[k]
    inner = f'''<div style="position: absolute; left: 0; right: 0; top: 52px; text-align: center; {POP}; font-size: 12px; font-weight: 600; letter-spacing: 4px; color: {BLUE}">RECEITECH</div>
<div style="position: absolute; left: 44px; right: 44px; top: 96px; display: flex; flex-direction: column; align-items: center; gap: 14px; text-align: center; {SERC}; color: {NAVY}; font-size: {size}px; line-height: 1.2; letter-spacing: -0.6px; text-wrap: balance"><span>{t1}</span><span>{t2}</span></div>
<img src="{U("COPO")}" alt="{ALT_COPO}" style="position: absolute; left: 100px; top: 352px; width: 340px; height: 270px; object-fit: cover; object-position: 45% 62%; border-radius: 14px">
<div style="position: absolute; left: 0; right: 0; bottom: 34px; display: flex; justify-content: center">{arrow()}</div>'''
    return box(CREAM, inner)


def p1_t7(k):
    """T7 (ref. Do I really need a website?): azul-claro, título em Poppins + serifa itálica, foto reta no canto de baixo."""
    t1, t2 = P1T[k]
    inner = f'''<div style="position: absolute; left: 0; right: 0; top: 50px; text-align: center; {POP}; font-size: 11px; font-weight: 600; letter-spacing: 3px; color: {NAVY}">RECEITECH</div>
<div style="position: absolute; left: 46px; right: 46px; top: 100px; {POP}; color: {NAVY}; font-size: 36px; font-weight: 700; line-height: 1.12; letter-spacing: -1.3px">{t1} <span style="{ITA}; font-weight: 400; font-size: 42px; letter-spacing: -0.4px">{t2}</span></div>
<img src="{U("COPO")}" alt="{ALT_COPO}" style="position: absolute; right: 46px; bottom: 46px; width: 300px; height: 300px; object-fit: cover; object-position: 40% 60%; border-radius: 18px">'''
    return box(LB, inner)


def p1_s2():
    inner = f'''<div style="position: absolute; left: 44px; right: 44px; top: 46px; color: {NAVY}; font-size: 27px; font-weight: 600; line-height: 1.16; letter-spacing: -0.8px; text-wrap: balance">{P1S2}</div>
<div style="position: absolute; left: 50%; top: 178px; transform: translateX(-50%)">{phone(lucro_ano_screen(), 510)}</div>
<img src="{U("LOGOB")}" alt="receitech" style="position: absolute; right: 44px; bottom: 26px; height: 20px; width: auto">'''
    return box(SKY, inner)


SLIDES01P1 = [
    ("D01_P1_T1a", "01/12 · P1 · 1.1 (T2, frase a)", lambda: p1_t2("a")),
    ("D01_P1_T1b", "01/12 · P1 · 1.2 (T2, frase b)", lambda: p1_t2("b")),
    ("D01_P1_T1c", "01/12 · P1 · 1.3 (T2, frase c)", lambda: p1_t2("c")),
    ("D01_P1_T1t7", "01/12 · P1 · 1.4 (T7, frase a)", lambda: p1_t7("a")),
    ("D01_P1_S2", "01/12 · P1 · tela 2 (lucro mês a mês)", p1_s2),
]

if __name__ == "__main__":
    if os.environ.get("P1V"):
        emit(SLIDES01P1)
    if os.environ.get("P2V"):
        emit(SLIDES30P2B)
    print("ok", MODE, OUT)
