"""Posts de 14/12/2026.
Post 1 (FOTO ÚNICA, 11h): lista de compras da semana do Natal (Necessário para a semana, 21 a 27 de dezembro),
retomado do P1 de 10/12 e 11/12 (sem resposta). Foto natal_trufas_1 (nunca usada).
Opções: T9 navy (A, B, C) e N12 (D, E, F) com as 3 frases. Feed real: 09/12 T2 (serifa) e 30/11 N7 (serifa) ao lado.
Uso: python3 d1214.py local|canvas [OUT]   (env P1V=1 Post 1)"""
import os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "local"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/d1214"
_argv = sys.argv
sys.argv = ["d1211.py", MODE, OUT]
exec(open('/home/claude/receitech-social/gerador/posts/d1211.py').read().split('\nif __name__ == "__main__"', 1)[0])
sys.argv = _argv
os.makedirs(OUT, exist_ok=True)

SLIDES14P1 = [
    ("D1214_P1_A", "14/12 · P1 · A (T9, frase 1)", lambda: p1_t9("1")),
    ("D1214_P1_B", "14/12 · P1 · B (T9, frase 2)", lambda: p1_t9("2")),
    ("D1214_P1_C", "14/12 · P1 · C (T9, frase 3)", lambda: p1_t9("3")),
    ("D1214_P1_D", "14/12 · P1 · D (N12, frase 1)", lambda: p1_n12("1")),
    ("D1214_P1_E", "14/12 · P1 · E (N12, frase 2)", lambda: p1_n12("2")),
    ("D1214_P1_F", "14/12 · P1 · F (N12, frase 3)", lambda: p1_n12("3")),
]

if __name__ == "__main__":
    if os.environ.get("P1V"):
        emit(SLIDES14P1)
    print("ok", MODE, OUT)
