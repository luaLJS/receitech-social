"""Posts de 31/12/2026 (7h50 de Brasília).
O P1 de 24/12 (entregas do dia 31 de dezembro) expirou sem resposta (24 a 30/12) e saiu do canvas.
Post 1 (CARROSSEL, 2 telas): aba Resumo, ganhos do negócio x dinheiro que de fato entrou (ponte), dezembro.
Nunca saiu no feed do Instagram (no TikTok saiu a saúde financeira em 27/11). Oferecido como troca de 26 a 30/12.
Frases sem "a conta" solto (regra de 08 e 10/12): "conta bancária do negócio".
Feed real conferido no Instagram pelo Chrome (31/12): fixados = sorteio 29/12 e reel @dani; o post novo cai na 3ª casa,
ao lado do reel e em cima do reel branco/azul do cupom DONNALE -> T8 navy (foto reta) ou T7 azul-claro (recorte no canto).
Fotos nunca postadas: natal_tortaholandesa_2 (T8) e natal_tortaholandesa_1.png (recorte, T7).
Buffer: conector fora do ar (CLIENT_HTTP_NOT_IMPLEMENTED).
Uso: P1V=1 python3 d1231.py local|canvas [OUT]"""
import os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "local"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/d1231"
_argv = sys.argv
sys.argv = ["d1206.py", MODE, OUT]
exec(open('/home/claude/receitech-social/gerador/posts/d1206.py').read().split('\nif __name__ == "__main__"', 1)[0])
sys.argv = _argv
os.makedirs(OUT, exist_ok=True)

HVY31 = "font-family: 'Inter Tight', 'Poppins', sans-serif"
ITA31 = "font-family: 'Instrument Serif', Georgia, serif; font-style: italic"
LB31 = "#EBF5FF"

F31 = {
    "1": ("Ganhou R$ 3.000 em dezembro e só entrou R$ 1.600 na conta bancária do negócio?", "O Receitech mostra onde está a diferença."),
    "2": ("Ganhos de dezembro: R$ 3.000. Na conta bancária do negócio: R$ 1.600.", "O Receitech mostra o porquê, em reais."),
    "3": ("O Receitech mostra quanto o seu negócio ganhou em dezembro.", "E quanto disso de fato entrou na conta bancária."),
}
F31 = {k: (a.replace("R$ ", "R$&nbsp;"), b.replace("R$ ", "R$&nbsp;")) for k, (a, b) in F31.items()}
S2_31 = "Sinal recebido, cliente que ainda não pagou, parcela da batedeira: cada diferença aparece em reais."
# ponte: 3.000 + 400 - 1.300 - 300 - 200 = 1.600
assert 3000 + 400 - 1300 - 300 - 200 == 1600


def resumo_dez_screen():
    h = resumo_ponte_screen()
    assert "<span>Novembro</span>" in h and "ganhos em novembro" in h
    h = h.replace("<span>Novembro</span>", "<span>Dezembro</span>").replace("ganhos em novembro", "ganhos em dezembro")
    assert "ovembro" not in h
    return h


def p1_t8(k):
    """T8 navy (ref. what you get as a client): frase pesada branca em cima, foto reta embaixo."""
    a, b = F31[k]
    inner = f'''<div style="position: absolute; left: 44px; right: 50px; top: 60px; color: #FFFFFF; {HVY31}; font-weight: 800">
<div style="font-size: 36px; line-height: 1.05; letter-spacing: -1.4px; text-wrap: balance">{a}</div>
<div style="margin-top: 16px; color: #CFE2FF; font-size: 22px; line-height: 1.18; letter-spacing: -0.6px; text-wrap: balance">{b}</div></div>
<img src="{U("TH2")}" alt="{ALT_TH2}" style="position: absolute; left: 44px; top: 318px; width: 452px; height: 362px; object-fit: cover; object-position: 50% 78%; border-radius: 16px">'''
    return box(NAVY, inner)


def p1_t7(k):
    """T7 azul-claro (ref. Do I really need a website?): título pesado + itálico, frase menor, objeto grande no canto."""
    a, b = F31[k]
    inner = f'''<div style="position: absolute; left: 46px; right: 46px; top: 64px; {POP}; color: {NAVY}; font-size: 33px; font-weight: 700; line-height: 1.12; letter-spacing: -1.2px; text-wrap: balance">{a}</div>
<div style="position: absolute; left: 46px; right: 150px; top: 262px; {ITA31}; color: {BLUE}; font-size: 36px; line-height: 1.05">{b}</div>
<img src="{U("TH1")}" alt="{ALT_TH1}" style="position: absolute; right: -40px; bottom: 26px; width: 430px; height: auto">'''
    return box(LB31, inner)


def p1_s2():
    inner = f'''<div style="position: absolute; left: 44px; right: 44px; top: 46px; color: {NAVY}; {HVY31}; font-weight: 800; font-size: 29px; line-height: 1.1; letter-spacing: -1.1px; text-wrap: balance">{S2_31}</div>
<div style="position: absolute; left: 50%; margin-left: -130px; top: 196px">{phone(resumo_dez_screen(), 560)}</div>
<img src="{U("LOGOB")}" alt="receitech" style="position: absolute; right: 28px; bottom: 24px; height: 22px; width: auto">'''
    return box(LB31, inner)


SLIDES31P1 = [
    ("D1231_P1_1", "31/12 · P1 · 1 (T8 navy, frase 1)", lambda: p1_t8("1")),
    ("D1231_P1_2", "31/12 · P1 · 2 (T8 navy, frase 2)", lambda: p1_t8("2")),
    ("D1231_P1_3", "31/12 · P1 · 3 (T8 navy, frase 3)", lambda: p1_t8("3")),
    ("D1231_P1_4", "31/12 · P1 · 4 (T7 azul-claro, frase 1)", lambda: p1_t7("1")),
    ("D1231_P1_S2", "31/12 · P1 · 5 tela 2 (aba Resumo, dezembro)", p1_s2),
]

if __name__ == "__main__":
    if os.environ.get("P1V"):
        emit(SLIDES31P1)
    print("ok", MODE, OUT)
