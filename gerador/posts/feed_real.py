"""Simulação do feed real do Instagram (capas já postadas, ordem do Buffer) com posts novos no topo.
Uso: python3 feed_real.py OUT.png "LABEL1=caminho1.jpg" ["LABEL2=caminho2.jpg" ...]  (o 1º argumento fica no canto de cima à esquerda)"""
import sys
from PIL import Image, ImageDraw, ImageFont
R = "/home/claude/receitech-social/"
# feed real, do mais novo pro mais antigo (Instagram, status sent no Buffer; 20/11 deu erro e não entrou)
REAL = [
    ("29/12 sorteio", R + "gerador/posts/feed_sorteio_1229.jpg"),  # carrossel do sorteio da panela mexedora (postado pela Luana; imagem aproximada)
    ("09/12 T2", R + "2026-12-02/p1_s1_melhor_mes.jpg"),
    ("30/11 N7", R + "2026-11-30/p1_s1_mais_barato.jpg"),
    ("Reel 26/11", None),
    ("26/11 N6", R + "2026-11-26/p1_s1_caixa.jpg"),
    ("25/11 N2", R + "2026-11-25/p2_s1_precificacao_foto.jpg"),
    ("25/11 T4", R + "2026-11-25/p1_meta_vendas.jpg"),
    ("24/11 N5", R + "2026-11-24/p2_s1_batedeira.jpg"),
    ("23/11 N1", R + "2026-11-23/p1_s1_bolo_inteiro.jpg"),
    ("19/11 T3", R + "2026-11-19/p1_s1_prazo_encomenda.jpg"),
    ("18/11 N2", R + "2026-11-18/p1_s1_gas_forno.jpg"),
]
TW, TH, G, LH = 240, 320, 4, 26
F = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", 14)
FB = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", 15)


def build(new, rows=3):
    items = [(l, p, True) for l, p in new] + [(l, p, False) for l, p in REAL]
    items = items[: rows * 3]
    W = 3 * TW + 2 * G
    H = rows * (TH + LH) + (rows - 1) * 20
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    for i, (lab, p, isnew) in enumerate(items):
        x = (i % 3) * (TW + G)
        y = (i // 3) * (TH + LH + 20)
        if p:
            t = Image.open(p).convert("RGB").resize((TW, TH), Image.LANCZOS)
            im.paste(t, (x, y))
        else:
            d.rectangle([x, y, x + TW - 1, y + TH - 1], fill="#D0D5DD")
            d.text((x + 16, y + TH // 2 - 10), "Reel @dani.caramello", font=FB, fill="#475467")
        if isnew:
            d.rectangle([x, y, x + TW - 1, y + TH - 1], outline="#F79009", width=4)
        d.text((x + 2, y + TH + 3), lab, font=F, fill="#101828")
    return im


if __name__ == "__main__":
    out = sys.argv[1]
    new = [tuple(a.split("=", 1)) for a in sys.argv[2:]]
    build(new).save(out)
    print(out)
