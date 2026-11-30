#!/usr/bin/env python3
"""Compose les visuels promotionnels dans PhotoCraft (ArtCraft), calque par calque.

Chaque visuel est un vrai document à calques, modifiable à la main dans PhotoCraft (ou
Photoshop) : fond, téléphone (forme vectorielle avec ombre et lueur), capture de l'app en
objet dynamique détourée par l'écran, titres en texte éditable, pastilles. Le script
enregistre le document (.psd) et son rendu (.png ou .jpg).

    python3 promo_craft.py <spec.json> <dossier de travail>

spec.json (écrit par promo.js) : liste de {"kind", "out", "psd", "background", …}.
Prérequis : photocraft-cli dans le PATH (github.com/storytold/photocraft, CLI macOS).
"""
import json
import os
import shutil
import subprocess
import sys

INK = "#f1edf9"
MUTED = "#cfc5e4"
PINK = "#ff5fa2"
VIOLET = "#b36bff"
ACCENT = "#e879c9"  # milieu du dégradé violet → rose de l'app
FONT = "Inter"


class Craft:
    """Session PhotoCraft sans interface (photocraft-cli serve, JSON ligne par ligne)."""

    def __init__(self, work):
        self.p = subprocess.Popen(
            ["photocraft-cli", "serve", "--no-gpu", "--automation-read-root", work,
             "--automation-read-root", os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
             "--automation-write-root", work],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)
        self.n = 0
        self.work = work

    def call(self, method, params=None):
        self.n += 1
        self.p.stdin.write(json.dumps({"id": self.n, "method": method, "params": params or {}}) + "\n")
        while True:
            line = self.p.stdout.readline()
            if not line:
                raise RuntimeError("photocraft-cli s'est arrêté")
            msg = json.loads(line)
            if msg.get("id") == self.n:
                break
        if not msg.get("ok"):
            raise RuntimeError(f"{method} {json.dumps(params)[:300]} : {msg.get('error')}")
        return msg.get("result")

    def do(self, command, **params):
        return self.call("engine.execute", {"command": command, "params": params})

    def place(self, path, **params):
        """Image incorporée en objet dynamique ; rend l'identifiant du calque."""
        r = self.call("doc.place", {"path": path, "smartObject": True, **params})
        return r["layer"] if isinstance(r, dict) and "layer" in r else r

    def close(self):
        self.p.stdin.close()
        self.p.wait()


def text(c, x, y, s, size, color=INK, weight=400, name=None, align="left", accent=None, box=None, leading=None):
    """Calque de texte ; `accent` = (début, fin) colorés en rose violet."""
    p = {"text": s, "font": FONT, "size": size, "color": color, "weight": weight, "align": align, "name": name or s[:40]}
    if box:
        p["box"] = box
    else:
        p["x"], p["y"] = x, y
    if leading:
        p["leading"] = leading
    r = c.do("type.create", **p)
    # La graisse passée à la création n'est pas reprise par le texte de paragraphe.
    c.do("type.setStyle", layer=r["layer"], weight=weight)
    for a, b in accent or []:
        c.do("type.setStyle", layer=r["layer"], range=[a, b], color=ACCENT)
    return r


def emoji_split(label):
    """« 🔥 Sûr de moi » → ("🔥", "Sûr de moi") ; PhotoCraft ne dessine pas les emojis en couleur."""
    head, _, rest = label.partition(" ")
    if rest and not any(ch.isalnum() for ch in head):
        return head, rest
    return None, label


def emoji_png(work, e):
    return os.path.join(work, "emoji", "-".join(f"{ord(ch):x}" for ch in e) + ".png")


def pill(c, x, y, label, size, gradient=False, name="Pastille", right=False):
    """Pastille arrondie (forme, emoji en image, texte), (x, y) = coin haut gauche (haut droit
    si `right`) ; rend (calques, largeur)."""
    pad_x, pad_y = size * 0.75, size * 0.45
    e, label = emoji_split(label)
    h = size * 1.2 + 2 * pad_y
    ex = x + pad_x + (size * 1.25 if e else 0)
    t = c.do("type.create", text=label, x=ex, y=y + pad_y + size * 0.95, font=FONT, size=size,
             weight=700 if gradient else 600, color=INK, name=label)
    x0, _, x1, _ = t["bounds"]
    c.do("layer.translate", layer=t["layer"], dx=int(round(ex - x0)), dy=0)
    w = (x1 - x0) + (ex - x) + pad_x
    fill = {"gradient": {"stops": [[0, VIOLET], [1, PINK]], "angle": 0, "style": "linear"}} if gradient else "#1e1830"
    stroke = None if gradient else {"width": 2, "color": "#2f2747", "align": "inside"}
    s = c.do("shape.create", kind="roundedRect", rect=[x, y, w, h], radii=h / 2, fill=fill, stroke=stroke, name=name)
    c.do("layer.moveTo", layer=s["layer"], target=t["layer"], position="below")
    layers = [s["layer"], t["layer"]]
    if e:
        layers.append(c.place(emoji_png(c.work, e), scale=size * 1.5 / 160 * 100, center=[x + pad_x + size * 0.5, y + h / 2]))
    if gradient:
        c.do("layer.layerStyle.dropShadow", layer=s["layer"], color="#ff5fa2", opacity=45, distance=size * 0.5, size=size * 1.6, angle=90, blend="normal")
    if right:
        for lid in layers:
            c.do("layer.translate", layer=lid, dx=int(-w), dy=0)
    return layers, w


def phone(c, x, y, w, shot, rotate=0, name="Téléphone"):
    """Téléphone : coque, écran arrondi, capture détourée par l'écran, encoche."""
    pad, r_out, r_in = w * 7 / 252, w * 34 / 252, w * 27 / 252
    sw = w - 2 * pad
    sh = sw * 16 / 9
    h = sh + 2 * pad
    body = c.do("shape.create", kind="roundedRect", rect=[x, y, w, h], radii=r_out, fill="#1b1528",
                stroke={"width": max(1, w / 250), "color": "#3a2f55", "align": "inside"}, name="Coque")["layer"]
    c.do("layer.layerStyle.dropShadow", layer=body, color="#000000", opacity=60, distance=w * 0.11, size=w * 0.26, angle=90, blend="multiply")
    c.do("layer.layerStyle.outerGlow", layer=body, color=VIOLET, opacity=30, size=w * 0.24, add=True)
    screen = c.do("shape.create", kind="roundedRect", rect=[x + pad, y + pad, sw, sh], radii=r_in, fill="#000000", name="Écran")["layer"]
    cap = c.place(shot, scale=sw / 1080 * 100, center=[x + w / 2, y + pad + sh / 2])
    c.do("layer.setProps", layer=cap, name="Capture")
    c.do("layer.createClippingMask", layer=cap)
    nw = w * 0.22
    notch = c.do("shape.create", kind="roundedRect", rect=[x + (w - nw) / 2, y + w * 13 / 252, nw, w * 9 / 252],
                 radii=w * 4.5 / 252, fill="#0b0812", name="Encoche")["layer"]
    layers = [body, screen, cap, notch]
    if rotate:
        c.do("edit.transform", layers=layers, rotate=rotate, reference="center")
    c.do("layer.select", layer=body)
    for lid in layers[1:]:
        c.do("layer.select", layer=lid, mode="add")
    return c.do("layer.groupLayers", name=name)


def group(c, layers, name, rotate=0):
    if rotate:
        c.do("edit.transform", layers=layers, rotate=rotate, reference="center")
    c.do("layer.select", layer=layers[0])
    for lid in layers[1:]:
        c.do("layer.select", layer=lid, mode="add")
    c.do("layer.groupLayers", name=name)


def spans(s):
    """« a *b* c » → texte sans astérisques et plages (début, fin) des passages en accent."""
    out, ranges, start = "", [], None
    for ch in s:
        if ch == "*":
            if start is None:
                start = len(out)
            else:
                ranges.append((start, len(out)))
                start = None
        else:
            out += ch
    return out, ranges


def store_phone(c, v):
    """Capture Play Store 1080 × 1920 : titre, sous-titre, téléphone, pastille."""
    title, acc = spans(v["title"])
    text(c, 0, 0, title, 88, weight=800, name="Titre", align="center", accent=acc, box=[50, 70, 980, 230], leading=96)
    text(c, 0, 0, v["sub"], 43, color=MUTED, name="Sous-titre", align="center", box=[90, 318, 900, 140], leading=56)
    phone(c, 162, 486, 756, v["shot"])
    if v.get("sticker"):
        x, y, rot = v["stickerAt"]  # x < 0 : distance au bord droit
        layers, _ = pill(c, 1080 + x if x < 0 else x, y, v["sticker"], 40, gradient=True, right=x < 0)
        group(c, layers, "Pastille", rotate=rot)


def tags(c, x, y, rows, size, step):
    """Étiquettes en rangées : `rows` = liste de rangées de libellés."""
    for row in rows:
        cx = x
        for t in row:
            _, w = pill(c, cx, y, t, size, name=t)
            cx += w + 12
        y += step


def brand(c, x, y, size, name="Logo"):
    r = text(c, x, y, "YouLiar", size, weight=800, name=name)
    c.do("type.setStyle", layer=r["layer"], range=[3, 7], color=PINK)
    c.do("type.setStyle", layer=r["layer"], tracking=-20)
    return r


def feature(c, v):
    """Bannière Play Store 1024 × 500."""
    c.place(v["icon"], scale=120 / 512 * 100, center=[124, 150])
    brand(c, 60, 290, 78)
    text(c, 64, 338, "Le détecteur de mensonges de soirée", 27, color="#d9d1ea", name="Accroche")
    tags(c, 64, 370, v["tags"], 19, 52)
    phone(c, 610, 96, 190, v["shots"][0], rotate=-8, name="Téléphone gauche")
    phone(c, 790, 40, 190, v["shots"][1], rotate=6, name="Téléphone droit")


def banner(c, v):
    """Bandeau du README 1280 × 640."""
    c.place(v["icon"], scale=110 / 512 * 100, center=[135, 175])
    brand(c, 74, 335, 96)
    text(c, 80, 395, "Le détecteur de mensonges\nde soirée", 34, color="#d9d1ea", name="Accroche", leading=42)
    tags(c, 80, 462, v["tags"], 20, 58)
    phone(c, 660, 150, 230, v["shots"][0], rotate=-9, name="Téléphone gauche")
    phone(c, 1000, 150, 230, v["shots"][2], rotate=9, name="Téléphone droit")
    phone(c, 830, 70, 230, v["shots"][1], name="Téléphone central")


def main():
    spec, work = sys.argv[1], sys.argv[2]
    os.makedirs(os.path.join(work, "out"), exist_ok=True)
    c = Craft(work)
    try:
        for v in json.load(open(spec)):
            c.call("doc.open", {"path": v["background"]})
            c.do("layer.setProps", name="Fond")
            {"phone": store_phone, "feature": feature, "banner": banner}[v["kind"]](c, v)
            c.call("doc.save", {"path": v["psd"]})
            # PhotoCraft n'écrit que dans le dossier de travail : rendu copié ensuite.
            flat = os.path.join(work, "out", os.path.basename(v["out"]))
            c.call("doc.save", {"path": flat})
            c.call("doc.close", {})
            shutil.copyfile(flat, v["out"])
            print("✓", os.path.basename(v["out"]))
    finally:
        c.close()


if __name__ == "__main__":
    main()
