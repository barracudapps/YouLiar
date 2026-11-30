#!/usr/bin/env python3
"""Cadre de téléphone du film, dessiné dans PhotoCraft (ArtCraft) : coque vectorielle à
l'écran évidé, ombre, lueur violette et encoche, sur fond transparent. Le film glisse les
rushes dessous (scripts/ad/edit.py) : la coque masque les coins carrés de la vidéo.

    python3 frame.py <dossier de travail>
        → frame.png (anneau, au-dessus), frame-back.png (ombre, dessous), frame.psd, frame.json
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "store"))
from promo_craft import Craft, VIOLET  # noqa: E402

W = 690                       # largeur de la coque (px), format vertical
PAD = W * 7 / 252             # bordure autour de l'écran (mêmes proportions que les visuels)
SW = W - 2 * PAD              # écran 9:16
SH = SW * 16 / 9
H = SH + 2 * PAD
MARGIN = 150                  # place pour l'ombre et la lueur


def main():
    work = sys.argv[1]
    c = Craft(work)
    try:
        cw, ch = int(W + 2 * MARGIN), int(H + 2 * MARGIN)
        c.call("doc.new", {"width": cw, "height": ch, "background": "transparent", "name": "Cadre"})
        x, y = MARGIN, MARGIN
        # Arrière : coque pleine avec ombre et lueur, sous la vidéo.
        back = c.do("shape.create", kind="roundedRect", rect=[x, y, W, H], radii=W * 34 / 252, fill="#0b0812", name="Arrière")["layer"]
        c.do("layer.layerStyle.dropShadow", layer=back, color="#000000", opacity=55, distance=W * 0.08, size=W * 0.2, angle=90, blend="multiply")
        c.do("layer.layerStyle.outerGlow", layer=back, color=VIOLET, opacity=40, size=W * 0.2, add=True)
        # Anneau : coque évidée et encoche, sans effet, par-dessus la vidéo.
        ring = c.do("shape.create", kind="roundedRect", rect=[x, y, W, H], radii=W * 34 / 252, fill="#1b1528",
                    stroke={"width": 3, "color": "#3a2f55", "align": "inside"}, name="Coque")["layer"]
        c.do("shape.create", kind="roundedRect", rect=[x + PAD, y + PAD, SW, SH], radii=W * 27 / 252, addTo=ring, op="subtract")
        nw = W * 0.22
        notch = c.do("shape.create", kind="roundedRect", rect=[x + (W - nw) / 2, y + W * 13 / 252, nw, W * 9 / 252],
                     radii=W * 4.5 / 252, fill="#0b0812", name="Encoche")["layer"]
        c.call("doc.save", {"path": os.path.join(work, "frame.psd")})
        c.do("layer.setProps", layers=[ring, notch], visible=False)
        c.call("doc.save", {"path": os.path.join(work, "frame-back.png")})
        c.do("layer.setProps", layers=[ring, notch], visible=True)
        c.do("layer.setProps", layer=back, visible=False)
        c.call("doc.save", {"path": os.path.join(work, "frame.png")})
        c.call("doc.close", {})
    finally:
        c.close()
    # Géométrie pour le montage : centre de l'écran par rapport au centre de l'image.
    json.dump({"canvas": [cw, ch], "screen": [SW, SH], "screen_center": [cw / 2, MARGIN + PAD + SH / 2]},
              open(os.path.join(work, "frame.json"), "w"))
    print("✓ frame.png", cw, "×", ch)


def logo(work, icon):
    """Bloc logo transparent (icône, « YouLiar », accroche) pour l'ouverture et la fin."""
    from promo_craft import brand, text, MUTED  # noqa: E402
    c = Craft(work)
    try:
        c.call("doc.new", {"width": 1000, "height": 620, "background": "transparent", "name": "Logo"})
        c.place(icon, scale=230 / 512 * 100, center=[500, 135])
        b = brand(c, 0, 0, 150)
        x0, _, x1, _ = b["bounds"]
        c.do("layer.translate", layer=b["layer"], dx=int(500 - (x0 + x1) / 2), dy=430 - b["bounds"][3] + 0)
        text(c, 0, 0, "Le détecteur de mensonges de soirée", 44, color=MUTED, name="Accroche", align="center", box=[0, 470, 1000, 80])
        c.call("doc.save", {"path": os.path.join(work, "logo.psd")})
        c.call("doc.save", {"path": os.path.join(work, "logo.png")})
        c.call("doc.close", {})
    finally:
        c.close()
    print("✓ logo.png")


if __name__ == "__main__":
    main()
    logo(sys.argv[1], os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "store", "graphics", "icon-512.png")))
