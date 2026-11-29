"""Download the instrument and drum samples Anasasis uses, as plain .mp3 files.

Sources (all keyless, public):
  - Instruments: FluidR3 General MIDI soundfont, as packaged by gleitz/midi-js-soundfonts (via jsDelivr).
    Each instrument comes as one .js file with every note as base64 MP3; we keep every 3rd semitone
    (the app pitch-shifts by up to 1 semitone to fill the gaps).
  - Drum kits: the Tone.js example drum samples (tonejs.github.io/audio/drum-samples).

Usage:  python scripts/fetch_sounds.py [out_dir]      (default: public/sounds)
Writes  <out>/inst/<name>/<midi>.mp3, <out>/kits/<kit>/<part>.mp3 and <out>/manifest.json.
Check the licences of both sources before a public launch.
"""
import base64, json, os, re, sys, urllib.request

SF = "https://cdn.jsdelivr.net/gh/gleitz/midi-js-soundfonts@gh-pages/FluidR3_GM/"
KITS_URL = "https://tonejs.github.io/audio/drum-samples/"
UA = {"User-Agent": "anasasis-sound-fetch/0.1"}

# name, label, group, lowest midi, highest midi
INSTRUMENTS = [
    ("distortion_guitar", "Distortion guitar", "Guitars", 28, 84),
    ("overdriven_guitar", "Overdriven guitar", "Guitars", 28, 84),
    ("electric_guitar_clean", "Clean electric", "Guitars", 36, 88),
    ("electric_guitar_muted", "Muted guitar", "Guitars", 28, 76),
    ("acoustic_guitar_steel", "Acoustic guitar", "Guitars", 36, 88),
    ("acoustic_guitar_nylon", "Nylon guitar", "Guitars", 36, 88),
    ("guitar_harmonics", "Guitar harmonics", "Guitars", 48, 96),
    ("electric_bass_finger", "Finger bass", "Bass", 24, 64),
    ("electric_bass_pick", "Pick bass", "Bass", 24, 64),
    ("slap_bass_1", "Slap bass", "Bass", 24, 64),
    ("synth_bass_1", "Synth bass", "Bass", 24, 64),
    ("acoustic_grand_piano", "Grand piano", "Keys", 36, 96),
    ("electric_piano_1", "Electric piano", "Keys", 36, 96),
    ("rock_organ", "Rock organ", "Keys", 36, 96),
    ("church_organ", "Church organ", "Keys", 24, 96),
    ("music_box", "Music box", "Keys", 60, 100),
    ("vibraphone", "Vibraphone", "Keys", 48, 96),
    ("string_ensemble_1", "Strings", "Strings", 36, 96),
    ("tremolo_strings", "Tremolo strings", "Strings", 36, 96),
    ("pizzicato_strings", "Pizzicato strings", "Strings", 36, 96),
    ("violin", "Violin", "Strings", 55, 100),
    ("cello", "Cello", "Strings", 36, 76),
    ("orchestral_harp", "Harp", "Strings", 36, 100),
    ("flute", "Flute", "Winds & brass", 60, 100),
    ("pan_flute", "Pan flute", "Winds & brass", 60, 100),
    ("shakuhachi", "Shakuhachi", "Winds & brass", 55, 96),
    ("harmonica", "Harmonica", "Winds & brass", 55, 96),
    ("trumpet", "Trumpet", "Winds & brass", 52, 90),
    ("brass_section", "Brass section", "Winds & brass", 36, 88),
    ("french_horn", "French horn", "Winds & brass", 36, 80),
    ("sitar", "Sitar", "World", 40, 90),
    ("shanai", "Shehnai", "World", 52, 96),
    ("koto", "Koto", "World", 48, 96),
    ("kalimba", "Kalimba", "World", 48, 96),
    ("steel_drums", "Steel drums", "World", 48, 96),
    ("bagpipe", "Bagpipe", "World", 48, 90),
    ("voice_oohs", "Voice (oohs)", "Voices", 40, 84),
    ("choir_aahs", "Choir (aahs)", "Voices", 36, 88),
    ("lead_2_sawtooth", "Saw lead", "Synths", 36, 96),
    ("lead_1_square", "Square lead", "Synths", 36, 96),
    ("pad_2_warm", "Warm pad", "Synths", 36, 88),
    ("pad_8_sweep", "Sweep pad", "Synths", 36, 88),
    ("orchestra_hit", "Orchestra hit", "Hits", 48, 72),
    ("timpani", "Timpani", "Hits", 36, 60),
    ("tubular_bells", "Tubular bells", "Hits", 48, 84),
    ("taiko_drum", "Taiko", "Hits", 36, 60),
    ("reverse_cymbal", "Reverse cymbal", "Hits", 48, 72),
    ("tenor_sax", "Tenor sax", "Winds & brass", 44, 80),
    ("fretless_bass", "Fretless bass", "Bass", 24, 64),
    ("electric_guitar_jazz", "Jazz guitar", "Guitars", 40, 84),
]
KITS = ["acoustic-kit", "Kit3", "Kit8", "LINN", "CR78", "KPR77", "R8", "Stark", "TheCheebacabra1", "4OP-FM", "Bongos", "Techno"]
KIT_PARTS = ["kick", "snare", "hihat", "tom1", "tom2", "tom3"]
NN = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


def note_to_midi(k):
    m = re.match(r"^([A-G]b?)(-?\d)$", k)
    return NN.index(m.group(1)) + (int(m.group(2)) + 1) * 12 if m else -1


def is_mp3(b):
    return b[:3] == b"ID3" or (len(b) > 1 and b[0] == 0xFF and (b[1] & 0xE0) == 0xE0)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    out = args[0] if args else os.path.join(os.path.dirname(__file__), "..", "public", "sounds")
    out = os.path.abspath(out)
    manifest = {"instruments": {}, "kits": {}}
    total = 0
    skip_existing = "--missing" in sys.argv
    old = {}
    mpath = os.path.join(out, "manifest.json")
    if skip_existing and os.path.exists(mpath):
        with open(mpath) as f:
            old = json.load(f)
    for name, label, group, lo, hi in INSTRUMENTS:
        if skip_existing and name in old.get("instruments", {}):
            manifest["instruments"][name] = old["instruments"][name]
            continue
        try:
            txt = get(SF + name + "-mp3.js").decode("utf-8")
            body = txt[txt.index("{", txt.index("MIDI.Soundfont.")): txt.rindex("}") + 1]
            notes = json.loads(re.sub(r",\s*}$", "}", body))
        except Exception as e:
            print(f"  ! {name}: {e}")
            continue
        avail = sorted((note_to_midi(k), v) for k, v in notes.items() if lo <= note_to_midi(k) <= hi)
        keep = [(m, v) for m, v in avail if (m - lo) % 3 == 0] or avail
        d = os.path.join(out, "inst", name)
        os.makedirs(d, exist_ok=True)
        kept = []
        for m, uri in keep:
            data = base64.b64decode(uri.split(",", 1)[1])
            if not is_mp3(data):
                continue
            with open(os.path.join(d, f"{m}.mp3"), "wb") as f:
                f.write(data)
            kept.append(m)
            total += len(data)
        manifest["instruments"][name] = {"label": label, "group": group, "notes": kept}
        print(f"  {label:<20} {len(kept):>2} notes")
    for kit in KITS:
        if skip_existing and kit in old.get("kits", {}):
            manifest["kits"][kit] = old["kits"][kit]
            continue
        d = os.path.join(out, "kits", kit)
        os.makedirs(d, exist_ok=True)
        parts = []
        for p in KIT_PARTS:
            try:
                data = get(f"{KITS_URL}{kit}/{p}.mp3")
            except Exception:
                continue
            if not is_mp3(data):
                continue
            with open(os.path.join(d, p + ".mp3"), "wb") as f:
                f.write(data)
            parts.append(p)
            total += len(data)
        manifest["kits"][kit] = parts
        print(f"  kit {kit:<16} {', '.join(parts)}")
    with open(os.path.join(out, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    print(f"Done: {len(manifest['instruments'])} instruments, {len(manifest['kits'])} kits, {total/1e6:.1f} MB -> {out}")


if __name__ == "__main__":
    main()
