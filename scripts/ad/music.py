#!/usr/bin/env python3
"""Musique du film publicitaire, composée note par note dans SoundCraft (ArtCraft).

32 s à 120 BPM (16 mesures de 2 s), la mineur : la – fa – do – sol. Le découpage suit le
montage (scripts/ad/edit.py) :
  mesures 0-1  (0-4 s)   accroche : battement de cœur, nappe, tic-tac
  mesures 2-8  (4-18 s)  logo puis étapes du jeu : rythme complet, basse, arpège dès la 6
  mesure 9     (18-20 s) roulement de caisse claire
  mesure 10    (20-22 s) suspense : l'aiguille hésite, nappe et cœur seuls
  mesures 11-13 (22-28 s) « Léa MENTAIT ! » : cymbale et reprise complète
  mesures 14-15 (28-32 s) carte de fin : accord tenu, dernier coup

    python3 music.py <dossier de travail> <sortie.wav>
"""
import json
import os
import subprocess
import sys

TPB = 960          # ticks par temps (noire) dans SoundCraft
BAR = 4 * TPB
SR = 48000
BARS = 16
SECONDS = BARS * 2

CHORDS = [  # (basse, accord de la nappe, notes de l'arpège)
    (45, [57, 60, 64], [69, 72, 76, 81]),   # la mineur
    (41, [53, 57, 60], [65, 69, 72, 77]),   # fa
    (48, [55, 60, 64], [67, 72, 76, 79]),   # do
    (43, [55, 59, 62], [67, 71, 74, 79]),   # sol
]

KICK, SNARE, CLAP, HAT, OPEN, CRASH, TOM = 36, 38, 39, 42, 46, 49, 45


def compose():
    notes = {"drums": [], "bass": [], "pad": [], "arp": []}

    def n(track, pitch, beat, length=0.5, vel=100):
        notes[track].append({"pitch": pitch, "start_ticks": int(round(beat * TPB)), "length_ticks": int(round(length * TPB)), "velocity": vel})

    for bar in range(BARS):
        b0 = bar * 4
        bass, pad, arp = CHORDS[bar % 4]
        full = 2 <= bar <= 8 or 11 <= bar <= 13
        # Battement de cœur (accroche, suspense) : deux coups sourds par mesure.
        if bar in (0, 1, 10):
            n("drums", KICK, b0, vel=70)
            n("drums", KICK, b0 + 0.75, vel=52)
            n("drums", KICK, b0 + 2, vel=70)
            n("drums", KICK, b0 + 2.75, vel=52)
            for i in range(8):
                n("drums", HAT, b0 + i * 0.5, 0.25, 34 if i % 2 else 46)
        if full:
            for beat in range(4):
                n("drums", KICK, b0 + beat, vel=112)
                n("drums", HAT, b0 + beat + 0.5, 0.25, 72)
                n("drums", HAT, b0 + beat, 0.25, 44)
            n("drums", SNARE, b0 + 1, vel=96)
            n("drums", CLAP, b0 + 3, vel=92)
            n("drums", SNARE, b0 + 3, vel=84)
            if bar % 2:
                n("drums", OPEN, b0 + 3.5, 0.5, 70)
            # Basse en croches, octave sur les contretemps.
            for i in range(8):
                n("bass", bass + (12 if i % 2 else 0), b0 + i * 0.5, 0.45, 104 if i % 2 == 0 else 86)
        if bar == 9:
            for beat in range(2):
                n("drums", KICK, b0 + beat, vel=104)
            n("drums", SNARE, b0 + 1, vel=90)
            for i in range(8):  # roulement qui monte
                n("drums", SNARE, b0 + 2 + i * 0.25, 0.25, 60 + i * 7)
            n("bass", bass, b0, 2, 100)
        if bar in (2, 11, 14):
            n("drums", CRASH, b0, 2, 118)
        # Nappe : accord tenu sur toute la mesure (tenu jusqu'au bout à la fin).
        if bar < 14:
            for p in pad:
                n("pad", p, b0, 4, 62 if bar < 2 or bar == 10 else 78)
        # Arpège en doubles croches.
        if 6 <= bar <= 8 or 11 <= bar <= 13:
            for i in range(16):
                n("arp", arp[i % 4] + (12 if i % 8 >= 4 else 0), b0 + i * 0.25, 0.2, 70 if i % 4 else 92)
    # Carte de fin : accord final tenu, basse et dernier coup.
    end = 14 * 4
    for p in CHORDS[0][1] + [69]:
        n("pad", p, end, 7, 90)
    n("bass", 33, end, 3, 120)
    n("bass", 45, end, 3, 100)
    n("drums", KICK, end, vel=127)
    n("drums", TOM, end + 6, 0.5, 90)
    n("drums", KICK, end + 7, vel=110)
    n("drums", CRASH, end + 7, 1, 100)
    return notes


INSTRUMENTS = {
    "drums": ("drum_synth", {"level": -3, "kick_decay": 380, "kick_tune": -2, "snare_snappy": 70, "hat_decay": 60, "cymbal_decay": 2600}),
    "bass": ("subtractive_synth", {"osc1_wave": 0, "osc2_wave": 1, "osc2_semitones": -12, "osc_mix": 40, "cutoff": 520, "resonance": 35,
                                   "filter_env_amount": 45, "filter_decay": 140, "amp_decay": 180, "amp_sustain": 60, "amp_release": 60, "level": -7}),
    "pad": ("subtractive_synth", {"osc1_wave": 0, "osc2_wave": 0, "osc2_detune": 14, "cutoff": 1400, "resonance": 10, "filter_env_amount": 10,
                                  "amp_attack": 260, "amp_decay": 900, "amp_sustain": 80, "amp_release": 900, "level": -15}),
    "arp": ("subtractive_synth", {"osc1_wave": 1, "osc2_wave": 3, "osc2_semitones": 12, "osc_mix": 30, "cutoff": 3200, "resonance": 25,
                                  "filter_env_amount": 35, "amp_decay": 120, "amp_sustain": 20, "amp_release": 90, "level": -17}),
}


def main():
    work, out = sys.argv[1], sys.argv[2]
    os.makedirs(work, exist_ok=True)
    notes = compose()
    lines = ['event.tempo {"bpm":120}']
    for i, (name, (plugin, params)) in enumerate(INSTRUMENTS.items(), start=1):
        lines.append(f'track.new {json.dumps({"kind": "instrument", "name": name, "instrument": plugin})}')
        lines.append(f'mix.instrument {json.dumps({"track": i, "plugin": plugin, "params": params})}')
    for i, name in enumerate(INSTRUMENTS, start=1):
        lines.append(f'midi.new_clip {json.dumps({"track": i, "start": 0, "length": SECONDS * SR})}')
    # Les clips MIDI reçoivent leurs identifiants dans l'ordre de création : on les relit.
    head = os.path.join(work, "music-head.txt")
    open(head, "w").write("\n".join(lines) + "\n")
    res = subprocess.run(["soundcraft-cli", "script", head], capture_output=True, text=True, check=True).stdout
    clips = [json.loads(line.split(": ", 1)[1])["clip"] for line in res.splitlines() if line.startswith("midi.new_clip")]
    for clip, name in zip(clips, INSTRUMENTS):
        for note in notes[name]:
            lines.append(f'midi.note_add {json.dumps({"clip": clip, **note})}')
    wav = os.path.join(work, "music.wav")
    lines.append(f'file.bounce_mix {json.dumps({"path": wav, "format": "wav", "bit_depth": 24, "start": 0, "end": SECONDS * SR, "normalize": True})}')
    lines.append(f'session.save_as {json.dumps({"path": os.path.join(work, "youliar-music.scraft"), "replace": True})}')
    script = os.path.join(work, "music.txt")
    open(script, "w").write("\n".join(lines) + "\n")
    subprocess.run(["soundcraft-cli", "script", script], check=True, stdout=subprocess.DEVNULL)
    os.replace(wav, out)
    print("✓", out, sum(len(v) for v in notes.values()), "notes")


if __name__ == "__main__":
    main()
