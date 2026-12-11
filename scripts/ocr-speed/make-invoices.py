#!/usr/bin/env python3
"""Draw dense, entirely fictional invoices as scans: the public test documents hold little text.

usage: make-invoices.py <out dir> <font.ttf> [count]
needs: pip install pillow
"""
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ITEMS = ["Vis inox A2", "Cable souple", "Peinture satinee", "Joint torique", "Plaque de platre", "Main d'oeuvre", "Location nacelle", "Ampoule LED"]
PAGE = (1654, 2339)  # A4 at 200 dpi
ROWS = 38


def invoice(number: int, font_path: str) -> Image.Image:
    rng = random.Random(number)
    page = Image.new("RGB", PAGE, "white")
    draw = ImageDraw.Draw(page)
    title, body = ImageFont.truetype(font_path, 44), ImageFont.truetype(font_path, 25)
    draw.text((110, 100), "MonApp Fournitures SARL", "black", title)
    for line, text in enumerate(["12 rue de l'Exemple, 00000 Ville", f"Facture FX-2026-{number:04d}", "Date 15/03/2026    Echeance 14/04/2026"]):
        draw.text((110, 190 + line * 40), text, "black", body)
    for row in range(ROWS):
        quantity, price = rng.randint(1, 40), rng.randint(150, 90000) / 100
        cells = [f"REF-{rng.randint(10000, 99999)}", f"{rng.choice(ITEMS)} {rng.randint(2, 90)} mm", str(quantity), f"{price:.2f}", "20 %", f"{quantity * price:.2f}"]
        for left, text in zip((110, 330, 880, 1010, 1190, 1340), cells):
            draw.text((left, 380 + row * 46), text, "black", body)
    draw.text((110, 2200), "Paiement par virement a 30 jours, penalites de retard au taux legal en vigueur.", "black", body)
    return page.rotate(rng.uniform(-0.6, 0.6), Image.BICUBIC, fillcolor="white").filter(ImageFilter.GaussianBlur(0.7))


def main() -> None:
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for number in range(1, int(sys.argv[3]) + 1 if len(sys.argv) > 3 else 7):
        invoice(number, sys.argv[2]).save(out / f"invoice-{number}.jpg", quality=70)


if __name__ == "__main__":
    main()
