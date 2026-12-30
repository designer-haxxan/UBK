"""Generate assets/images/whatsapp-qr.svg from the official WhatsApp URL.

Needs:  pip install segno
Usage:  python _build/make_qr.py
"""
import os
import re
import sys

import segno

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from whatsapp import wa_url, WA_NUMBER_DISPLAY  # noqa: E402  (core import is harmless: no pages are built)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "images", "whatsapp-qr.svg")

DARK = "#0b1148"
BORDER = 4                      # quiet zone, in modules
LOGO_RATIO = 0.17               # logo width as a share of the symbol (error level M tolerates this)

# Official WhatsApp glyph (Bootstrap Icons, MIT) on the WhatsApp green
GLYPH = ("M13.601 2.326A7.85 7.85 0 0 0 7.994 0C3.627 0 .068 3.558.064 7.926c0 1.399.366 2.76 1.057 3.965L0 16l4.204-1.102"
         "a7.9 7.9 0 0 0 3.79.965h.004c4.368 0 7.926-3.558 7.93-7.93A7.9 7.9 0 0 0 13.6 2.326zM7.994 14.521a6.6 6.6 0 0 1-3.356-.92"
         "l-.24-.144-2.494.654.666-2.43-.156-.251a6.56 6.56 0 0 1-1.007-3.505c0-3.626 2.957-6.584 6.591-6.584a6.56 6.56 0 0 1 4.66 1.931"
         " 6.56 6.56 0 0 1 1.928 4.66c-.004 3.639-2.961 6.592-6.592 6.592m3.615-4.934c-.197-.099-1.17-.578-1.353-.646-.182-.065-.315-.099"
         "-.445.099-.133.197-.513.646-.627.775-.114.133-.232.148-.43.05-.197-.1-.836-.308-1.592-.985-.59-.525-.985-1.175-1.103-1.372"
         "-.114-.198-.011-.304.088-.403.087-.088.197-.232.296-.346.1-.114.133-.198.198-.33.065-.134.034-.248-.015-.347-.05-.099-.445-1.076"
         "-.612-1.47-.16-.389-.323-.335-.445-.34-.114-.007-.247-.007-.38-.007a.73.73 0 0 0-.529.247c-.182.198-.691.677-.691 1.654"
         "s.71 1.916.81 2.049c.098.133 1.394 2.132 3.383 2.992.47.205.84.326 1.129.418.475.152.904.129 1.246.08.38-.058 1.171-.48 1.338-.943"
         ".164-.464.164-.86.114-.943-.049-.084-.182-.133-.38-.232")


def build():
    url = wa_url()
    qr = segno.make(url, error="m", micro=False)
    n = qr.symbol_size(border=0)[0]
    size = n + 2 * BORDER

    # merge horizontal runs of dark modules into one path (small, crisp file)
    d = []
    for y, row in enumerate(qr.matrix):
        x = 0
        while x < n:
            if row[x]:
                start = x
                while x < n and row[x]:
                    x += 1
                d.append(f"M{start + BORDER} {y + BORDER}h{x - start}v1h-{x - start}z")
            else:
                x += 1

    logo = n * LOGO_RATIO
    pad = logo * 0.14
    cx = cy = size / 2
    box = logo + 2 * pad
    scale = logo / 16
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size * 10}" height="{size * 10}" shape-rendering="crispEdges" role="img" aria-label="WhatsApp QR code">
<title>WhatsApp: {WA_NUMBER_DISPLAY}</title>
<rect width="{size}" height="{size}" fill="#fff"/>
<path fill="{DARK}" d="{''.join(d)}"/>
<rect x="{cx - box / 2:.2f}" y="{cy - box / 2:.2f}" width="{box:.2f}" height="{box:.2f}" rx="{box * 0.22:.2f}" fill="#fff" shape-rendering="geometricPrecision"/>
<g shape-rendering="geometricPrecision"><circle cx="{cx}" cy="{cy}" r="{logo / 2:.2f}" fill="#25D366"/>
<g transform="translate({cx - logo * 0.34:.3f} {cy - logo * 0.34:.3f}) scale({scale * 0.68:.4f})"><path fill="#fff" d="{GLYPH}"/></g></g>
</svg>
"""
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"QR version {qr.version} ({n}x{n} modules), {len(svg) // 1024} KB -> {OUT}")
    print("encodes:", url)


if __name__ == "__main__":
    build()
