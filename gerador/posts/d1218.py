"""Posts de 18/12/2026.
Post 1 (FOTO ÚNICA): lista de compras da semana do Natal (21 a 27 de dezembro), retomado de 10, 11, 14 e 16/12 (sem resposta).
Hoje: opção I = mesmo layout azul de G/H (estrutura do T9, texto pesado) com a frase 2, pra ela comparar as 3 frases no mesmo layout.
Buffer fora do ar nesta execução; Chrome com 2 navegadores e nenhum escolhido (só banco de fotos).
Uso: python3 d1218.py local|canvas [OUT]   (env P1V=1 Post 1)"""
import os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "local"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/d1218"
_argv = sys.argv
sys.argv = ["d1216.py", MODE, OUT]
exec(open('/home/claude/receitech-social/gerador/posts/d1216.py').read().split('\nif __name__ == "__main__"', 1)[0])
sys.argv = _argv
os.makedirs(OUT, exist_ok=True)

SLIDES18P1 = [
    ("D1218_P1_I", "18/12 · P1 · I (azul, texto pesado, frase 2)", lambda: p1_azul("2")),
]

if __name__ == "__main__":
    if os.environ.get("P1V"):
        emit(SLIDES18P1)
    print("ok", MODE, OUT)
