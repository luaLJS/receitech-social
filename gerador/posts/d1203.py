"""Posts de 03/12/2026.
Post 1 (carrossel, 11h): o P1 de 02/12 (lucro mês a mês), aprovado e exportado mas não agendado -> imagens de 2026-12-02.
Post 2 (foto única, 18h): ganhos x dinheiro na conta (aba Resumo, ponte), retomado de 30/11 e 01/12 (sem resposta).
Foto nova natal_tortaholandesa_2 (torta holandesa fatiada; Instagram via Google Imagens pelo Chrome, 03/12).
Uso: python3 d1203.py local|canvas [OUT]   (env P2V=1 rodada 1 do Post 2)"""
import os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "local"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/d1203"
_argv = sys.argv
sys.argv = ["d1201.py", MODE, OUT]
exec(open('/home/claude/receitech-social/gerador/posts/d1201.py').read().split('\nif __name__ == "__main__"', 1)[0])
sys.argv = _argv
os.makedirs(OUT, exist_ok=True)

IMGS["TH2"] = "natal_tortaholandesa_2.jpg"
BLOBS["TH2"] = os.environ.get("BLOB_TH2", "/_blob/PENDENTE")
ALT_TH2 = "Torta holandesa fatiada, com cobertura de chocolate e biscoitos em volta"
ITA = "font-family: 'Instrument Serif', Georgia, serif; font-style: italic"


def resumo_ponte_screen():
    """Resumo de novembro: os dois cartões, o veredito (Saudável) e a ponte."""
    html = ponte_screen()
    strip = (f'<div style="margin-top: 12px; padding: 10px 12px; border-radius: 12px; background: #ECFDF3; font-size: 13px; line-height: 1.35; color: {DARK}">'
             f'<b style="color: {GREEN}">Saudável</b> · O negócio teve ganhos em novembro, e o dinheiro de fato entrou.</div>')
    anchor = '<div style="margin-top: 22px; font-size: 18px; font-weight: 700; line-height: 1.25">Por que os dois números são diferentes</div>'
    assert anchor in html
    return html.replace(anchor, strip + anchor)


P4T = {
    "a": ("Ganhou R$ 3.000 e só entrou R$ 1.600 na conta?", "O Receitech mostra onde está a diferença."),
    "b": ("Lucro de R$ 3.000. Na conta, R$ 1.600.", "O Receitech mostra o porquê, em reais."),
    "c": ("Por que o dinheiro na conta não bate com o lucro?", "O Receitech mostra, em reais."),
}


def photo_full(k, pos="50% 50%", dark=0.34):
    return (f'<img src="{U(k)}" alt="{ALT_TH2}" style="position: absolute; left: 0; top: 0; width: {PW}px; height: {PH}px; object-fit: cover; object-position: {pos}">'
            f'<div style="position: absolute; inset: 0; background: rgba(16,24,40,{dark})"></div>')


def p2_n12(k):
    """N12 (ref. my summer non-negotiables): foto inteira, título em cima (Poppins + serifa itálica), celular no centro."""
    t1, t2 = P4T[k]
    inner = f'''{photo_full("TH2", "50% 60%", 0.08)}
<div style="position: absolute; left: 0; right: 0; top: 0; height: 300px; background: linear-gradient(rgba(16,24,40,0.72), rgba(16,24,40,0.35) 70%, rgba(16,24,40,0))"></div>
<div style="position: absolute; left: 40px; right: 40px; top: 44px; text-align: center; color: #FFFFFF; text-wrap: balance">
<div style="{POP}; font-size: 31px; font-weight: 600; line-height: 1.12; letter-spacing: -1px">{t1}</div>
<div style="margin-top: 8px; {ITA}; font-size: 36px; line-height: 1.04">{t2}</div></div>
<div style="position: absolute; left: 50%; top: 244px; transform: translateX(-50%)">{phone(resumo_ponte_screen(), 640)}</div>'''
    return box(NAVY, inner)


def p2_t8(k):
    """T8 (ref. what you get as a client): foto inteira, texto branco no alto à esquerda, selo redondo; celular embaixo à direita."""
    t1, t2 = P4T[k]
    inner = f'''{photo_full("TH2", "30% 60%", 0.06)}
<div style="position: absolute; left: 0; right: 0; top: 0; height: 330px; background: linear-gradient(rgba(16,24,40,0.62), rgba(16,24,40,0))"></div>
<div style="position: absolute; left: 40px; right: 150px; top: 46px; {POP}; color: #FFFFFF; font-size: 31px; font-weight: 600; line-height: 1.13; letter-spacing: -1px">{t1} <span style="font-weight: 400; opacity: 0.92">{t2}</span></div>
<div style="position: absolute; left: 40px; top: 540px; width: 104px; height: 104px; border-radius: 52px; background: {BLUE}; display: flex; align-items: center; justify-content: center; text-align: center; transform: rotate(-12deg); {POP}; color: #FFFFFF; font-size: 15px; font-weight: 600; line-height: 1.1; z-index: 2">aba<br>Resumo</div>
<div style="position: absolute; right: 30px; top: 258px">{phone(resumo_ponte_screen(), 640)}</div>'''
    return box(NAVY, inner)


SLIDES03P2 = [
    ("D03_P2_N12a", "03/12 · P2 · 2.1 (N12, frase a)", lambda: p2_n12("a")),
    ("D03_P2_N12b", "03/12 · P2 · 2.2 (N12, frase b)", lambda: p2_n12("b")),
    ("D03_P2_N12c", "03/12 · P2 · 2.3 (N12, frase c)", lambda: p2_n12("c")),
    ("D03_P2_T8a", "03/12 · P2 · 2.4 (T8, frase a)", lambda: p2_t8("a")),
]

if __name__ == "__main__":
    if os.environ.get("P2V"):
        emit(SLIDES03P2)
    print("ok", MODE, OUT)
