"""Posts de 10/12/2026.
Post 1 (carrossel, 2 telas): lista de compras da semana do Natal (Minha rotina > Necessário para a semana),
21 a 27 de dezembro, somando cada encomenda e a produção pra estoque. Funcionalidade já saiu em 12/11 (C3);
todas as funcionalidades já apareceram no feed, esta é a mais antiga, com ângulo novo (semana do Natal).
Foto nova natal_trufas_1 (caixa com 6 trufas de Natal; Instagram via Google Imagens pelo Chrome, 10/12),
recorte natal_trufas_1_caixa.jpg (sem a tampa com selo).
Layout: N8 (ref. summer want list) sem as palavras soltas (rejeitadas em 16/11); alternativa T7.
Uso: python3 d1210.py local|canvas [OUT]   (env P1V=1 Post 1)"""
import os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "local"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/d1210"
_argv = sys.argv
sys.argv = ["d1206.py", MODE, OUT]
exec(open('/home/claude/receitech-social/gerador/posts/d1206.py').read().split('\nif __name__ == "__main__"', 1)[0])
sys.argv = _argv
os.makedirs(OUT, exist_ok=True)

IMGS["TRU"] = "natal_trufas_1_caixa.jpg"
BLOBS["TRU"] = os.environ.get("BLOB_TRU", "/_blob/PENDENTE")
ALT_TRU = "Caixa vermelha com seis trufas de chocolate decoradas, sobre toalha de Natal"
N8BG = "#8DB8FF"

# ===== números da lista (semana de 21 a 27 de dezembro) =====
LC = [("Trufas da Marina (42 un.)", 2), ("Bolo de Natal da Ana", 3), ("Pavê da Cláudia (2 travessas)", 3), ("100 brigadeiros pra estoque", 4)]
assert sum(q for _, q in LC) == 12
FORMINHAS = 42 + 100
CAIXAS6 = 42 // 6
assert CAIXAS6 * 6 == 42

P1T = {
    "a": "Encomendas de Natal anotadas? O Receitech monta a lista de compras da semana.",
    "b": "O Receitech soma os ingredientes de todas as encomendas da semana.",
    "c": "Quanto leite condensado comprar pro Natal? O Receitech soma todas as encomendas.",
}
P1_S2 = ("Cada encomenda da semana entra na conta.", "Toque no ingrediente e veja quanto cada pedido usa. Depois é só copiar a lista.")


def chev(up=False):
    d = '<path d="M6 15l6-6 6 6"></path>' if up else '<path d="M6 9l6 6 6-6"></path>'
    return svg(d, 16, SEC, 2.2)


def lrow(name, qty, open_=False, parts=None):
    head = (f'<div style="display: flex; align-items: center; justify-content: space-between; padding: 13px 0; border-bottom: 1px solid {DIV if not open_ else "transparent"}">'
            f'<span style="font-size: 16px">{name}</span>'
            f'<span style="display: flex; align-items: center; gap: 8px; font-size: 16px; font-weight: 700">{qty}{chev(open_)}</span></div>')
    if not parts:
        return head
    lines = "".join(f'<div style="display: flex; justify-content: space-between; padding: 6px 0; font-size: 13px; color: {SEC}"><span>{a}</span><span style="white-space: nowrap">{b} {"caixa" if b == 1 else "caixas"}</span></div>' for a, b in parts)
    return head + f'<div style="background: #F9FAFB; border-radius: 12px; padding: 8px 14px; margin-bottom: 8px">{lines}</div>'


def lista_natal_screen():
    back = svg('<path d="M15 18l-6-6 6-6"></path>', 22, DARK, 2.4)
    return f'''<div style="width: 390px; height: 844px; background: #FFFFFF; {POP}; color: {DARK}; overflow: hidden; display: flex; flex-direction: column; box-sizing: border-box; padding: 0 20px">
<div style="height: 56px"></div>
<div style="display: flex; align-items: center; gap: 12px; padding: 6px 0 12px">{back}<span style="font-size: 20px; font-weight: 700; letter-spacing: -0.4px">Necessário para a semana</span></div>
<span style="font-size: 13px; line-height: 1.4; color: {SEC}">Com base no que ainda falta produzir. Confira o que você já tem antes de comprar.</span>
<div style="margin-top: 14px"><span style="font-size: 12px; font-weight: 600; color: {BLUE}; background: {LBLUE}; padding: 5px 12px; border-radius: 20px">21 a 27 de dezembro</span></div>
<div style="margin-top: 16px; font-size: 11px; font-weight: 700; letter-spacing: 1px; color: {SEC}">INGREDIENTES</div>
{lrow("Leite condensado", "12 caixas", True, LC)}
{lrow("Creme de leite", "9 caixinhas")}
{lrow("Chocolate meio amargo", "2,4 kg")}
{lrow("Ovos", "30 un.")}
<div style="margin-top: 16px; font-size: 11px; font-weight: 700; letter-spacing: 1px; color: {SEC}">EMBALAGENS</div>
{lrow("Forminha nº 4", f"{FORMINHAS} un.")}
{lrow("Caixa pra 6 trufas", f"{CAIXAS6} un.")}
<div style="flex: 1"></div>
<div style="display: flex; gap: 10px; padding-bottom: 28px">
<span style="flex: 1; text-align: center; padding: 14px 0; border-radius: 12px; border: 1.5px solid {DIV}; font-size: 14px; font-weight: 600; color: {DARK}">Copiar lista</span>
<span style="flex: 1; text-align: center; padding: 14px 0; border-radius: 12px; background: {BLUE}; font-size: 14px; font-weight: 600; color: #FFFFFF">Compartilhar</span>
</div>
</div>'''


def p1_n8(k):
    """N8 (ref. summer want list): fundo azul, foto no meio, 'natal' grande em serifa itálica, 'lista de / compras' embaixo. Sem palavras soltas."""
    inner = f'''<div style="position: absolute; left: 70px; right: 70px; top: 40px; text-align: center; {POP}; color: #FFFFFF; font-size: 19px; font-weight: 600; line-height: 1.3; text-wrap: balance">{P1T[k]}</div>
<img src="{U("TRU")}" alt="{ALT_TRU}" style="position: absolute; left: 100px; top: 128px; width: 340px; height: 436px; object-fit: cover; object-position: 50% 50%">
<div style="position: absolute; left: 0; right: 0; bottom: 92px; text-align: center; {ITA}; color: #FFFFFF; font-size: 104px; line-height: 1">natal</div>
<div style="position: absolute; left: 60px; right: 60px; bottom: 40px; display: flex; justify-content: space-between; {POP}; color: #FFFFFF; font-size: 40px; font-weight: 600; letter-spacing: -1px"><span>lista de</span><span>compras</span></div>'''
    return box(N8BG, inner)


def p1_t7(k):
    """T7 (ref. Do I really need a website?): azul-claro, título grande em cima à esquerda, foto no canto de baixo à direita."""
    inner = f'''<div style="position: absolute; left: 40px; top: 44px; font-size: 11px; font-weight: 700; letter-spacing: 2px; color: {BLUE}">LISTA DE COMPRAS DE NATAL 🎄</div>
<div style="position: absolute; left: 40px; right: 60px; top: 76px; {POP}; color: {DARK}; font-size: 30px; font-weight: 600; line-height: 1.14; letter-spacing: -1px">{P1T[k]}</div>
<img src="{U("TRU")}" alt="{ALT_TRU}" style="position: absolute; right: 0; bottom: 0; width: 330px; height: 380px; object-fit: cover; object-position: 50% 40%">'''
    return box(LBLUE, inner)


def p1_s2():
    t, s = P1_S2
    inner = f'''<div style="position: absolute; left: 40px; right: 40px; top: 42px; {POP}; color: {DARK}">
<div style="font-size: 28px; font-weight: 600; line-height: 1.15; letter-spacing: -0.8px">{t}</div>
<div style="margin-top: 10px; font-size: 16px; line-height: 1.4; color: {DARK}; padding-right: 40px">{s}</div></div>
<div style="position: absolute; right: 36px; top: 196px">{phone(lista_natal_screen(), 640)}</div>
<img src="{U("TRU")}" alt="{ALT_TRU}" style="position: absolute; left: 30px; bottom: 40px; width: 170px; height: 210px; object-fit: cover; object-position: 50% 55%">
<img src="{U("LOGOB")}" alt="receitech" style="position: absolute; left: 36px; top: 222px; width: 96px; height: auto">'''
    return box(N8BG, inner)


SLIDES10P1 = [
    ("D10_P1_N8a", "10/12 · P1 · 1.1 (N8, frase a)", lambda: p1_n8("a")),
    ("D10_P1_N8b", "10/12 · P1 · 1.2 (N8, frase b)", lambda: p1_n8("b")),
    ("D10_P1_N8c", "10/12 · P1 · 1.3 (N8, frase c)", lambda: p1_n8("c")),
    ("D10_P1_T7a", "10/12 · P1 · 1.4 (T7, frase a)", lambda: p1_t7("a")),
    ("D10_P1_S2", "10/12 · P1 · tela 2", p1_s2),
]

if __name__ == "__main__":
    if os.environ.get("P1V"):
        emit(SLIDES10P1)
    print("ok", MODE, OUT)
