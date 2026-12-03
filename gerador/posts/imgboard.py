"""Gera um artboard .dc.html que só mostra uma imagem (blob) no tamanho do quadro.
Uso: python3 imgboard.py OUT.dc.html "título" /_blob/ID W H "alt" """
import sys, html
out, title, blob, w, h, alt = sys.argv[1:7]
t, a = html.escape(title), html.escape(alt, quote=True)
open(out, "w").write(f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{t}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width: {w}px; height: {h}px; background: #FFFFFF">
<img src="{blob}" alt="{a}" style="width: {w}px; height: {h}px; display: block">
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
''')
print(out)
