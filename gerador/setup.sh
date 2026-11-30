#!/bin/bash
# Recria os caminhos que os scripts esperam (/home/claude/assets, posts, fotos, cut, cut2).
set -e
G="$(cd "$(dirname "$0")" && pwd)"
for d in assets posts fotos cut cut2; do
  if [ ! -e /home/claude/$d ]; then ln -s "$G/$d" /home/claude/$d; fi
done
mkdir -p /mnt/user-data/outputs/artifacts/969fa822-132d-4a02-8ed1-b92e5c3beee1/project
pip install --break-system-packages -q playwright pillow rembg 2>/dev/null || true
# Fontes das capas instaladas localmente: o Google Fonts pode estar bloqueado no ambiente e aí
# o Chrome troca Instrument Serif / Inter Tight / Libre Caslon por uma serifa genérica (aconteceu em 30/11).
if ! fc-list | grep -qi "Instrument Serif"; then
  pip install --break-system-packages -q fonttools brotli 2>/dev/null || true
  T=$(mktemp -d); (cd "$T" && npm pack -q @fontsource/instrument-serif @fontsource/inter-tight @fontsource/libre-caslon-text >/dev/null 2>&1 && for f in *.tgz; do mkdir -p "${f%.tgz}" && tar xzf "$f" -C "${f%.tgz}"; done
  python3 - "$T" <<'EOF'
import glob, os, sys
from fontTools.ttLib import TTFont
os.makedirs(os.path.expanduser('~/.fonts'), exist_ok=True)
for f in glob.glob(sys.argv[1] + '/*/package/files/*-latin-*.woff2'):
    if '-ext-' in f or ('inter-tight' in f and not any(w in f for w in ['800-normal', '900-normal'])):
        continue
    t = TTFont(f); t.flavor = None; t.save(os.path.expanduser('~/.fonts/' + os.path.basename(f).replace('.woff2', '.ttf')))
EOF
  ); fc-cache -f >/dev/null
  fc-list | grep -qi "Instrument Serif" && echo "fontes ok" || echo "AVISO: Instrument Serif não instalada; as capas em serifa vão sair com fonte errada"
fi
which google-chrome || echo "AVISO: /usr/bin/google-chrome não encontrado; use playwright install chromium e troque executable_path"
echo "setup ok"
