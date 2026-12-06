"""Posts de 06/12/2026.
Post 1 (carrossel, 18h): o P1 de 02/12 (lucro mês a mês), aprovado e exportado mas nunca agendado -> imagens de 2026-12-02.
Post 2 (foto única): ganhos x dinheiro na conta (aba Resumo, ponte), retomado de 30/11, 01/12 e 03/12 (sem resposta).
Rodada nova: T6 (colagem, recorte da torta holandesa inteira) e N12 refeito (celular mais baixo, torta fatiada visível).
Frases sem "lucro" solto: o app chama de "Ganhos do negócio".
Uso: python3 d1206.py local|canvas [OUT]   (env P2V=1 rodada 1 do Post 2)"""
import os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "local"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/d1206"
_argv = sys.argv
sys.argv = ["d1203.py", MODE, OUT]
exec(open('/home/claude/receitech-social/gerador/posts/d1203.py').read().split('\nif __name__ == "__main__"', 1)[0])
sys.argv = _argv
os.makedirs(OUT, exist_ok=True)

IMGS["TH1"] = "natal_tortaholandesa_1.png"
BLOBS["TH1"] = os.environ.get("BLOB_TH1", "/_blob/PENDENTE")
ALT_TH1 = "Torta holandesa inteira com cobertura de chocolate, biscoitos na lateral e uma cereja em cima"
STICKER = "filter: drop-shadow(4px 0 0 #fff) drop-shadow(-4px 0 0 #fff) drop-shadow(0 4px 0 #fff) drop-shadow(0 -4px 0 #fff) drop-shadow(0 10px 18px rgba(16,24,40,0.25))"

P6T = {
    "a": ("Ganhou R$ 3.000 e só entrou R$ 1.600 na conta?", "O Receitech mostra onde está a diferença."),
    "b": ("Os ganhos do negócio dizem R$ 3.000. A conta diz R$ 1.600.", "O Receitech mostra o que separa um do outro."),
    "c": ("O Receitech mostra quanto o negócio ganhou e quanto entrou na conta.", "E explica a diferença."),
}


def p2_t6(k):
    """T6 (ref. Esenciales): fundo azul, título branco no alto, celular no centro, recorte com contorno branco embaixo à esquerda."""
    t1, t2 = P6T[k]
    inner = f'''<div style="position: absolute; left: 40px; right: 40px; top: 44px; text-align: center; {POP}; color: #FFFFFF; font-size: 26px; font-weight: 600; line-height: 1.18; letter-spacing: -0.8px; text-wrap: balance">{t1}<br><span style="color: #CFE2FF">{t2}</span></div>
<div style="position: absolute; left: 232px; top: 220px">{phone(resumo_ponte_screen(), 600)}</div>
<img src="{U("TH1")}" alt="{ALT_TH1}" style="position: absolute; left: 20px; top: 540px; width: 214px; height: auto; {STICKER}">'''
    return box(BLUE, inner)


def p2_n12b(k):
    """N12 refeito: torta fatiada inteira no fundo, título em cima, celular mais baixo pra torta aparecer dos lados."""
    t1, t2 = P6T[k]
    inner = f'''{photo_full("TH2", "50% 55%", 0.0)}
<div style="position: absolute; left: 0; right: 0; top: 0; height: 250px; background: linear-gradient(rgba(16,24,40,0.70), rgba(16,24,40,0.30) 75%, rgba(16,24,40,0))"></div>
<div style="position: absolute; left: 40px; right: 40px; top: 40px; text-align: center; color: #FFFFFF; text-wrap: balance">
<div style="{POP}; font-size: 29px; font-weight: 600; line-height: 1.12; letter-spacing: -1px">{t1}</div>
<div style="margin-top: 6px; {ITA}; font-size: 34px; line-height: 1.04">{t2}</div></div>
<div style="position: absolute; left: 50%; top: 318px; transform: translateX(-50%)">{phone(resumo_ponte_screen(), 560)}</div>'''
    return box(NAVY, inner)


SLIDES06P2 = [
    ("D06_P2_T6a", "06/12 · P2 · 2.1 (T6, frase a)", lambda: p2_t6("a")),
    ("D06_P2_T6b", "06/12 · P2 · 2.2 (T6, frase b)", lambda: p2_t6("b")),
    ("D06_P2_T6c", "06/12 · P2 · 2.3 (T6, frase c)", lambda: p2_t6("c")),
    ("D06_P2_N12a", "06/12 · P2 · 2.4 (N12, frase a)", lambda: p2_n12b("a")),
]

if __name__ == "__main__":
    if os.environ.get("P2V"):
        emit(SLIDES06P2)
    print("ok", MODE, OUT)
