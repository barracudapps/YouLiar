#!/usr/bin/env python3
"""Montage du film publicitaire dans FilmCraft (ArtCraft), piloté par son serveur MCP.

Même film en deux formats : vertical 1080 × 1920 (Stories, Reels, TikTok, Shorts) et
horizontal 1920 × 1080 (YouTube, Play Store, site). 32 s, calé sur la musique de
SoundCraft (scripts/ad/music.py, 120 BPM : une mesure = 2 s).

    python3 edit.py <dossier de travail> <vertical|horizontal> <sortie.mp4>

Le dossier de travail contient les rushes (footage/*.mp4), les fonds, le cadre et le logo
(PhotoCraft) et music.wav. Le projet FilmCraft est enregistré à côté du film (.fcproj).
"""
import json
import os
import sys

from craftmcp import Mcp

T = 254016000000          # ticks FilmCraft par seconde
FPS = 30
INK, PINK, MUTED = "#f1edf9", "#ff5fa2", "#cfc5e4"

# Scènes : (début, fin, rush, ligne blanche, ligne rose, sous-titre)
STEPS = [
    (8, 12, "profiles", "La machine apprend", "ta voix", "4 min de calibrage, gardé d'une partie à l'autre"),
    (12, 16, "polygraph", "Mens…", "ou dis la vérité", "Polygraphe en direct sur tous les écrans"),
    (16, 19, "voting", "Votez,", "pariez", "« Sûr de moi » : +2… ou −1"),
    (19, 25, "reveal", "La machine", "tranche", "Voix, pouls, hésitations : elle dit ce qui t'a trahi"),
    (25, 28, "finished", "Podium, trophées", "et revanche", "Maître menteur, Détecteur humain, Sang-froid…"),
]

LAYOUTS = {
    "vertical": {
        "size": (1080, 1920), "phone": (540, 1150), "phone_scale": 100,
        "title": dict(x=540, y1=250, y2=360, y3=450, size=96, sub=40, align="center", box=980),
        "hook": dict(y=820, size=104), "logo": (540, 900, 100), "end_logo": (540, 760, 100), "end_text": 1170,
    },
    "horizontal": {
        "size": (1920, 1080), "phone": (1410, 560), "phone_scale": 66,
        "title": dict(x=150, y1=430, y2=545, y3=640, size=100, sub=40, align="left", box=900),
        "hook": dict(y=470, size=110), "logo": (960, 540, 100), "end_logo": (960, 430, 90), "end_text": 820,
    },
}


def ticks(s):
    return int(round(s * T))


class Edit:
    def __init__(self, work, fmt):
        self.w, self.fmt, self.L = work, fmt, LAYOUTS[fmt]
        self.m = Mcp(["filmcraft-cli", "mcp"])
        frame = json.load(open(os.path.join(work, "frame.json")))
        self.frame = frame
        w, h = self.L["size"]
        self.m.run("file.newSequence", name=f"YouLiar {fmt}", width=w, height=h, fps=FPS, video=9, audio=1)
        files = ["bg-" + fmt + ".png", "frame-back.png", "frame.png", "logo.png", "music.wav"] + [f"footage/{s[2]}.mp4" for s in STEPS]
        items = self.m.json("media_import", paths=[os.path.join(work, f) for f in files])["items"]
        self.item = dict(zip(files, items))

    # --- outils ---------------------------------------------------------------------
    def place(self, file, track, start, end, source_in=0.0):
        r = self.m.run("timeline.place", item=self.item[file], track=track, seconds=start,
                       sourceIn={"seconds": source_in}, duration={"seconds": end - start}, audio=file.endswith(".wav"),
                       video=not file.endswith(".wav"))
        return r["clips"][0]

    def param(self, clip, effect, name, value, at=None):
        p = {"clip": clip, "effect": effect, "param": name, "value": value}
        if at is not None:
            p.update(time=ticks(at), keyframe=True)
        self.m.run("effects.setParam", **p)

    def keys(self, clip, effect, name, pairs, ease=True):
        """Images clés (temps de la séquence, valeur) ; adoucies sauf demande contraire."""
        for at, value in pairs:
            self.param(clip, effect, name, value, at)
        if ease:
            for at, _ in pairs:
                try:
                    self.m.run("effects.setInterpolation", clip=clip, effect=effect, param=name,
                               mediaTime=ticks(at - self.starts[clip]), interpolation="continuousBezier")
                except RuntimeError:
                    pass

    def text(self, s, x, y, size, color, start, end, track, align="center", style="ExtraBold", slide=36):
        c = self.m.run("graphics.newText", text=s, position=[x, y], size=size, font="Inter", fontStyle=style,
                       seconds=end - start, track=track, time=ticks(start))["clip"]
        self.m.run("graphics.set", clip=c, layer=0, props={"align": align, "fill_color": color})
        self.starts[c] = start
        self.appear(c, start, end, slide)
        return c

    def appear(self, clip, start, end, slide=36, pos=None, scale=None):
        """Entrée en fondu qui monte, sortie en fondu."""
        self.keys(clip, "opacity", "opacity", [(start, 0), (start + 0.35, 100), (end - 0.25, 100), (end, 0)])
        if slide:
            w, h = self.L["size"]
            cx, cy = pos or (w / 2, h / 2)
            self.keys(clip, "motion", "position", [(start, [cx, cy + slide]), (start + 0.45, [cx, cy])])
        if scale:
            self.keys(clip, "motion", "scale", [(start, scale[0]), (start + 0.5, scale[1])])

    # --- film -----------------------------------------------------------------------
    def build(self):
        self.starts = {}
        w, h = self.L["size"]
        L, ti = self.L, self.L["title"]
        # V1 : fond qui avance lentement.
        bg = self.place("bg-" + self.fmt + ".png", "V1", 0, 32)
        self.starts[bg] = 0
        self.keys(bg, "motion", "scale", [(0, 100), (32, 112)], ease=False)

        # 0-4 s : accroche.
        hk = L["hook"]
        self.text("Ce soir,", w / 2, hk["y"], hk["size"], INK, 0.25, 3.9, 6)
        self.text("quelqu'un va mentir.", w / 2, hk["y"] + hk["size"] * 1.15, hk["size"] * (0.86 if self.fmt == "vertical" else 1), PINK, 0.9, 3.9, 7)
        self.text("Mais qui ?", w / 2, hk["y"] + hk["size"] * 2.9, hk["size"] * 0.8, MUTED, 2.2, 3.9, 8, style="Bold")

        # 4-8 s : logo qui grossit.
        lx, ly, ls = L["logo"]
        logo = self.place("logo.png", "V6", 4, 8)
        self.starts[logo] = 4
        self.param(logo, "motion", "position", [lx, ly])
        self.keys(logo, "opacity", "opacity", [(4, 0), (4.3, 100), (7.75, 100), (8, 0)])
        self.keys(logo, "motion", "scale", [(4, ls * 0.82), (4.6, ls * 1.0), (8, ls * 1.05)])

        # 8-28 s : téléphone et étapes.
        px, py = L["phone"]
        k = L["phone_scale"] / 100
        cw, ch = self.frame["canvas"]
        sx, sy = self.frame["screen_center"]
        screen = (px + (sx - cw / 2) * k, py + (sy - ch / 2) * k)
        foot_scale = self.frame["screen"][0] / 720 * 100 * k
        enter, leave = (lambda c: [(8, [c[0], c[1] + h]), (8.6, list(c))]), (lambda c: [(27.6, list(c)), (28, [c[0], c[1] + h])])
        for file, track in (("frame-back.png", "V2"), ("frame.png", "V5")):
            c = self.place(file, track, 8, 28)
            self.starts[c] = 8
            self.param(c, "motion", "scale", L["phone_scale"])
            self.keys(c, "motion", "position", enter((px, py)) + leave((px, py)))
        for i, (start, end, rush, l1, l2, sub) in enumerate(STEPS):
            # Les rushes se chevauchent d'une demi-seconde pour le fondu enchaîné.
            a = start - (0.25 if i else 0)
            b = end + (0.25 if i < len(STEPS) - 1 else 0)
            c = self.place(f"footage/{rush}.mp4", "V3" if i % 2 == 0 else "V4", a, b, source_in=0.3 if rush != "reveal" else 0)
            self.starts[c] = a
            self.param(c, "motion", "scale", foot_scale)
            pos = []
            if i == 0:
                pos += enter(screen)
            if i == len(STEPS) - 1:
                pos += leave(screen)
            if pos:
                self.keys(c, "motion", "position", pos)
            else:
                self.param(c, "motion", "position", list(screen))
            if i:
                self.keys(c, "opacity", "opacity", [(a, 0), (a + 0.5, 100)], ease=False)
            # Titres de l'étape.
            x = ti["x"]
            self.text(l1, x, ti["y1"], ti["size"], INK, start + 0.1, end, 6, align=ti["align"])
            self.text(l2, x, ti["y2"], ti["size"], PINK, start + 0.3, end, 7, align=ti["align"])
            self.text(sub, x, ti["y3"], ti["sub"], MUTED, start + 0.5, end, 8, align=ti["align"], style="Medium")

        # 28-32 s : carte de fin.
        ex, ey, es = L["end_logo"]
        end_logo = self.place("logo.png", "V6", 28, 32)
        self.starts[end_logo] = 28
        self.param(end_logo, "motion", "position", [ex, ey])
        self.keys(end_logo, "opacity", "opacity", [(28, 0), (28.35, 100)])
        self.keys(end_logo, "motion", "scale", [(28, es * 0.85), (28.6, es)])
        y = L["end_text"]
        self.text("Gratuit · sans compte · sans internet", w / 2, y, 46, INK, 28.6, 32.2, 6, style="Bold", slide=24)
        self.text("Android · Mac · Windows · Linux", w / 2, y + 70, 40, MUTED, 28.9, 32.2, 8, style="Medium", slide=24)
        self.text("Disponible sur Google Play", w / 2, y + 165, 54, PINK, 29.3, 32.2, 7, slide=24)

        # Musique, avec fondu de sortie.
        mus = self.place("music.wav", "A1", 0, 32)
        try:
            self.m.run("sequence.applyAudioTransition", clip=mus, edge="out", frames=24)
        except RuntimeError as e:
            print("fondu audio :", e)

    def export(self, out, preview_dir=None):
        if preview_dir:
            for s in (2, 5.5, 10, 14, 17.5, 21, 23, 26.5, 30.5):
                self.m.png("render_frame", os.path.join(preview_dir, f"{self.fmt}-{s:04.1f}.png"), seconds=s, max_side=640)
        proj = os.path.splitext(out)[0] + ".fcproj"
        self.m.run("file.saveAs", path=proj)
        self.m.run("file.exportMedia", path=out, format="h264", crf=18, h264Profile="high", audioCodec="aac", loudnessLufs=-14, wait=True)
        self.m.close()


def main():
    work, fmt, out = sys.argv[1], sys.argv[2], sys.argv[3]
    e = Edit(work, fmt)
    e.build()
    e.export(out, os.environ.get("PREVIEW_DIR"))
    print("✓", out)


if __name__ == "__main__":
    main()
