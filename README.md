# Anasasis

**Hum it, get a song.** Hum a tune or beatbox a beat (or add words), and Anasasis turns it into a full song with a band. No instrument skills needed. By Sooraj Ram.

## What it does

- **Sing it** (main screen): record up to 15 seconds of humming and/or beatboxing. The app finds your beats, notes, tempo and key, picks a band that fits (or you choose), and builds a ~1–1.5 minute song around your idea. Optional lyrics are sung on the notes you hummed.
- **Play live**: lead a band in 10 genres, steer it with song-part pads, fills and stops.
- **From scratch**: every song part from every genre in one place; arrange your own song.
- **Change it**: plain-language requests ("faster and darker", "add a breakdown after the chorus") and quick questions.
- **Fine-tune** (optional, bottom of the page): key, tempo, mix, guitar tone, shareable song code.

Nothing you record leaves the device. There is no server, no API and no account.

## How it's built

- A single static page: `public/index.html` (all UI + audio engine, plain JavaScript and Web Audio).
- A thin Next.js wrapper serves it at `/` (see `next.config.ts`) so it deploys to Vercel like the other Musings apps.
- `public/sounds/`: instrument and drum samples (`manifest.json` lists them).
- `public/models/basic-pitch/` + `public/vendor/`: Spotify's Basic Pitch model and TensorFlow.js, stored locally so nothing loads from a CDN at run time. It's the only AI piece: it turns humming into notes, on the device. If it can't load, a built-in pitch tracker is used.
- `scripts/`: the scripts that downloaded the samples (`fetch_sounds.py`, `fetch_guitars.py`).
- `docs/GENRES.md`: how each genre band sounds.
- `data/` (git-ignored): old design prototypes, kept locally for reference.

## Run it locally

```bash
npm install
npm run dev        # http://localhost:3000
```

Production check: `npm run build` then `npm start`.

The microphone only works on `localhost` or HTTPS (Vercel gives HTTPS automatically). The in-app browser preview in Claude blocks microphones; test Sing it in Chrome or Edge.

## Deploy

1. In GitHub Desktop: *File → Add local repository* → `D:\Musings\anasasis` → create the repository → *Publish*.
2. In Vercel: *Add New → Project* → import the repo. It detects Next.js; no settings or environment variables needed.

APIs and keys: none.

## Credits and licences

- Tune detection: **Basic Pitch** by Spotify (Apache-2.0) with **TensorFlow.js** by Google (Apache-2.0).
- Real guitar and bass recordings: **tonejs-instruments** by Nicholas Brosowsky (CC-BY 3.0).
- HQ distortion guitar samples: **MusyngKite** soundfont (CC-BY-SA 3.0). Share-alike: check before any commercial release.
- Other instruments: **FluidR3 GM** soundfont (via gleitz/midi-js-soundfonts).
- Drum kits: **Tone.js** example drum samples.
- Fonts: Big Shoulders Display, Syne, DM Mono (Google Fonts).
