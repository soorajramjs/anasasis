# Setup guide

Everything you need to run, check, deploy and rebuild Anasasis. APIs and keys: none.

## How it's built

- A single static page: `public/index.html` (all UI + audio engine, plain JavaScript and Web Audio).
- A thin Next.js wrapper serves it at `/` (see `next.config.ts`) so it deploys to Vercel like the other Musings apps. `app/layout.tsx` only exists because the Next.js App Router needs one.
- `public/sounds/`: instrument and drum samples (`manifest.json` lists them).
- `public/models/basic-pitch/` + `public/vendor/`: Spotify's Basic Pitch model and TensorFlow.js, stored locally so nothing loads from a CDN at run time. It's the only AI piece: it turns humming into notes, on the device. If it can't load, a built-in pitch tracker is used. `public/vendor/README.md` lists versions and the two small edits made to Basic Pitch.
- `scripts/`: the scripts that downloaded the samples (`fetch_sounds.py`, `fetch_guitars.py`).
- `docs/GENRES.md`: how each genre band sounds.
- `data/` (git-ignored): old design prototypes, kept locally for reference.

`next.config.ts` also sets two kinds of headers:

- `Permissions-Policy: microphone=(self)`, so Sing it can use the mic on this site only.
- Long-lived cache headers for `/sounds`, `/models` and `/vendor`, since they never change between deploys.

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

## Re-downloading the samples

The samples are already in `public/sounds/`. You only need these scripts to rebuild them.

```bash
python scripts/fetch_sounds.py [out_dir]     # default: public/sounds
python scripts/fetch_guitars.py [out_dir]    # default: public/sounds; updates manifest.json
```

- `fetch_sounds.py` downloads the FluidR3 GM instruments (from gleitz/midi-js-soundfonts via jsDelivr, every 3rd semitone kept; the app pitch-shifts to fill the gaps) and the Tone.js example drum kits. It writes `inst/<name>/<midi>.mp3`, `kits/<kit>/<part>.mp3` and `manifest.json`.
- `fetch_guitars.py` adds real guitar and bass recordings from nbrosowsky/tonejs-instruments (CC-BY 3.0) and MusyngKite distortion, overdriven and muted guitars (CC-BY-SA 3.0). It records a `credit` for each in `manifest.json`.

Check the licences of all sources before a public or commercial launch. See the License section of the [README](../README.md#license).

## Credits and licences

- Tune detection: **Basic Pitch** by Spotify (Apache-2.0) with **TensorFlow.js** by Google (Apache-2.0).
- Real guitar and bass recordings: **tonejs-instruments** by Nicholas Brosowsky (CC-BY 3.0).
- HQ distortion guitar samples: **MusyngKite** soundfont (CC-BY-SA 3.0). Share-alike: check before any commercial release.
- Other instruments: **FluidR3 GM** soundfont (via gleitz/midi-js-soundfonts).
- Drum kits: **Tone.js** example drum samples.
- Fonts: Big Shoulders Display, Syne, DM Mono (Google Fonts).
