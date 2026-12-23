"""Posts de 23/12/2026.
Post 1 (CARROSSEL, 2 telas, 18h): entregas da véspera de Natal, reapresentado sem mudança (22/12 ficou sem resposta).
Mesmas telas de d1222.py (1.1 a 1.4 + tela 2); no canvas a linha D1222 foi renomeada pra 23/12.
Tirados do canvas: D1214, D1216 e D1218 (lista de compras da semana do Natal, expirada).
Buffer fora do ar (tools não carregam); Chrome conectado.
Uso: P1V=1 python3 d1223.py local|canvas [OUT]"""
import os, sys
exec(open('/home/claude/receitech-social/gerador/posts/d1222.py').read().split('\nif __name__ == "__main__"', 1)[0])

if __name__ == "__main__":
    if os.environ.get("P1V"):
        emit(SLIDES22P1)
    print("ok", MODE, OUT)
