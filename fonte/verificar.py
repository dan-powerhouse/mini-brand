"""Compara o vetor redesenhado com a arte original (referencia/mini-wordmark-grok.jpg).

Uso: python3 fonte/verificar.py   (requer rsvg-convert, numpy e Pillow)
"""
import os, subprocess, sys, tempfile
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build import wordmark

REF = os.path.join(HERE, "..", "referencia", "mini-wordmark-grok.jpg")
X0, Y0 = 589.5, 447.5  # posicao do wordmark na arte original

parts, _ = wordmark()
d = " ".join(p for *_, p in parts)
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1792" height="1008"><rect width="1792" height="1008"/>'
       f'<path transform="translate({X0} {Y0})" fill="#fff" d="{d}"/></svg>')
with tempfile.TemporaryDirectory() as t:
    s, p = os.path.join(t, "a.svg"), os.path.join(t, "a.png")
    open(s, "w").write(svg)
    subprocess.run(["rsvg-convert", s, "-o", p], check=True)
    a = np.array(Image.open(p).convert("L")) > 128
b = np.array(Image.open(REF).convert("L")) > 128
print(f"coincidencia (IoU): {(a & b).sum() / (a | b).sum():.1%}")
