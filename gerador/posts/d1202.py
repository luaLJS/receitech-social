"""Posts de 02/12/2026.
Post 1 (carrossel, 2 telas): lucro mês a mês, retomado de 01/12. Luana escolheu a 1.1 (T2, frase a)
e pediu pra tirar o "RECEITECH" do topo.
Uso: python3 d1202.py local|canvas [OUT]   (env P1F=1 versão final do Post 1)"""
import os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "local"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/d1202"
_argv = sys.argv
sys.argv = ["d1201.py", MODE, OUT]
exec(open('/home/claude/receitech-social/gerador/posts/d1201.py').read().split('\nif __name__ == "__main__"', 1)[0])
sys.argv = _argv
os.makedirs(OUT, exist_ok=True)


def p1_t2_final(k="a", size=33):
    """T2 sem o RECEITECH do topo; o bloco de texto sobe pra manter o respiro igual em cima."""
    t1, t2 = P1T[k]
    inner = f'''<div style="position: absolute; left: 44px; right: 44px; top: 78px; display: flex; flex-direction: column; align-items: center; gap: 14px; text-align: center; {SERC}; color: {NAVY}; font-size: {size}px; line-height: 1.2; letter-spacing: -0.6px; text-wrap: balance"><span>{t1}</span><span>{t2}</span></div>
<img src="{U("COPO")}" alt="{ALT_COPO}" style="position: absolute; left: 100px; top: 340px; width: 340px; height: 270px; object-fit: cover; object-position: 45% 62%; border-radius: 14px">
<div style="position: absolute; left: 0; right: 0; bottom: 40px; display: flex; justify-content: center">{arrow()}</div>'''
    return box(CREAM, inner)


SLIDES02P1 = [
    ("D02_P1_S1", "02/12 · P1 · tela 1 (1.1 sem RECEITECH, escolhida)", p1_t2_final),
    ("D01_P1_S2", "01/12 · P1 · tela 2 (lucro mês a mês)", p1_s2),
]

if __name__ == "__main__":
    if os.environ.get("P1F"):
        emit(SLIDES02P1)
    print("ok", MODE, OUT)
