"""Posts de 16/12/2026.
Post 1 (FOTO ÚNICA, 11h): lista de compras da semana do Natal (Necessário para a semana, 21 a 27 de dezembro),
retomado de 10/12, 11/12 e 14/12 (sem resposta desde o pedido de folha única em 11/12). Foto natal_trufas_1 (nunca usada).
Opções antigas (canvas D1214_P1_A a F: T9 navy e N12, ambos com serifa itálica) + opção nova G:
estrutura do T9 em azul #3D86F7 com texto pesado sem serifa, pra não emendar 3 capas de serifa
(09/12 T2 creme serifa e 30/11 N7 serifa ao lado no feed real). Caixa de trufas inteira, pra ler como doce no grid.
Uso: python3 d1216.py local|canvas [OUT]   (env P1V=1 Post 1)"""
import os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "local"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/d1216"
_argv = sys.argv
sys.argv = ["d1214.py", MODE, OUT]
exec(open('/home/claude/receitech-social/gerador/posts/d1214.py').read().split('\nif __name__ == "__main__"', 1)[0])
sys.argv = _argv
os.makedirs(OUT, exist_ok=True)

BLUE_ID = "#3D86F7"
HEAVY = "font-family: 'Inter Tight', 'Poppins', sans-serif"


def p1_azul(k, ph=None):
    """Estrutura do T9 (frase em cima, foto reta e larga, celular na frente cortado embaixo) em azul,
    com texto pesado sem serifa. Foto da caixa inteira de trufas."""
    a, b = F11[k]
    inner = f'''<div style="position: absolute; left: 34px; right: 34px; top: 40px; text-align: center; color: #FFFFFF">
<div style="{HEAVY}; font-weight: 800; font-size: 44px; line-height: 1.0; letter-spacing: -1.8px; text-wrap: balance">{a}</div>
<div style="margin-top: 12px; {HEAVY}; font-size: 21px; font-weight: 800; letter-spacing: -0.5px; line-height: 1.15; text-wrap: balance">{b} 🎄</div></div>
<img src="{U("TRF")}" alt="{ALT_TRF}" style="position: absolute; left: 36px; top: 236px; width: 468px; height: 330px; object-fit: cover; object-position: 50% 62%; border-radius: 18px">
<div style="position: absolute; left: 50%; margin-left: -124px; top: 410px">{phone(lista_natal_screen(), 540)}</div>'''
    return box(BLUE_ID, inner)


SLIDES16P1 = [
    ("D1216_P1_G", "16/12 · P1 · G (azul, texto pesado, frase 3)", lambda: p1_azul("3")),
    ("D1216_P1_H", "16/12 · P1 · H (azul, texto pesado, frase 1)", lambda: p1_azul("1")),
]

if __name__ == "__main__":
    if os.environ.get("P1V"):
        emit(SLIDES16P1)
    print("ok", MODE, OUT)
