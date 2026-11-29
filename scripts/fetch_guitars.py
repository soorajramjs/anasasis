"""Download better guitar and bass samples for Anasasis.

1. Real recordings from nbrosowsky/tonejs-instruments (samples: CC-BY 3.0, credit required):
   clean electric guitar + electric bass as WAV (no MP3 artefacts), acoustic + nylon guitar as MP3.
   The app runs the clean electric guitar through its own amp + cabinet, so distortion is real
   (chords distort together) instead of baked into each note.
2. Higher-quality sampled distortion from the MusyngKite soundfont (gleitz/midi-js-soundfonts,
   CC-BY-SA 3.0): distortion, overdriven and muted guitar, every 3rd semitone.

Usage: python scripts/fetch_guitars.py [out_dir]   (default: public/sounds)  -> updates manifest.json
"""
import base64, json, os, re, sys, urllib.request

UA = {"User-Agent": "anasasis-sound-fetch/0.1"}
TJS = "https://nbrosowsky.github.io/tonejs-instruments/samples/"
API = "https://api.github.com/repos/nbrosowsky/tonejs-instruments/contents/samples/"
MK = "https://cdn.jsdelivr.net/gh/gleitz/midi-js-soundfonts@gh-pages/MusyngKite/"
NN = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
SH = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}

REAL = [  # (folder in library, our name, label, group, extension)
    ("guitar-electric", "real_guitar_electric", "Real electric guitar", "Guitars", "wav"),
    ("bass-electric", "real_bass_electric", "Real electric bass", "Bass", "wav"),
    ("guitar-acoustic", "real_guitar_acoustic", "Real acoustic guitar", "Guitars", "mp3"),
    ("guitar-nylon", "real_guitar_nylon", "Real nylon guitar", "Guitars", "mp3"),
]
MKS = [("distortion_guitar", "mk_distortion_guitar", "Distortion guitar (HQ)", 28, 84),
       ("overdriven_guitar", "mk_overdriven_guitar", "Overdriven guitar (HQ)", 28, 84),
       ("electric_guitar_muted", "mk_electric_guitar_muted", "Muted guitar (HQ)", 28, 76)]


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
        return r.read()


def tjs_midi(name):  # "Cs2" -> 37
    m = re.match(r"^([A-G])(s?)(-?\d)$", name)
    return SH[m.group(1)] + (1 if m.group(2) else 0) + (int(m.group(3)) + 1) * 12 if m else -1


def mk_midi(k):
    m = re.match(r"^([A-G]b?)(-?\d)$", k)
    return NN.index(m.group(1)) + (int(m.group(2)) + 1) * 12 if m else -1


def main():
    out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "public", "sounds"))
    mpath = os.path.join(out, "manifest.json")
    man = json.load(open(mpath))
    total = 0
    for folder, name, label, group, ext in REAL:
        listing = json.loads(get(API + folder))
        files = [x["name"] for x in listing if x["name"].endswith("." + ext)]
        d = os.path.join(out, "inst", name); os.makedirs(d, exist_ok=True)
        notes = []
        for f in files:
            m = tjs_midi(f.rsplit(".", 1)[0])
            if m < 0:
                continue
            data = get(TJS + folder + "/" + f)
            open(os.path.join(d, f"{m}.{ext}"), "wb").write(data)
            notes.append(m); total += len(data)
        man["instruments"][name] = {"label": label, "group": group, "notes": sorted(notes), "ext": ext,
                                    "credit": "tonejs-instruments by Nicholas Brosowsky (CC-BY 3.0)"}
        print(f"  {label:<26} {len(notes):>2} notes ({ext})")
    for src, name, label, lo, hi in MKS:
        txt = get(MK + src + "-mp3.js").decode("utf-8")
        body = txt[txt.index("{", txt.index("MIDI.Soundfont.")): txt.rindex("}") + 1]
        notes = json.loads(re.sub(r",\s*}$", "}", body))
        avail = sorted((mk_midi(k), v) for k, v in notes.items() if lo <= mk_midi(k) <= hi)
        keep = [(m, v) for m, v in avail if (m - lo) % 3 == 0]
        d = os.path.join(out, "inst", name); os.makedirs(d, exist_ok=True)
        kept = []
        for m, uri in keep:
            data = base64.b64decode(uri.split(",", 1)[1])
            open(os.path.join(d, f"{m}.mp3"), "wb").write(data); kept.append(m); total += len(data)
        man["instruments"][name] = {"label": label, "group": "Guitars", "notes": kept,
                                    "credit": "MusyngKite soundfont (CC-BY-SA 3.0)"}
        print(f"  {label:<26} {len(kept):>2} notes (mp3)")
    json.dump(man, open(mpath, "w"), indent=1)
    print(f"Done: {total/1e6:.1f} MB added -> {out}")


if __name__ == "__main__":
    main()
