<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.svg">
    <img src="docs/assets/banner-light.svg" alt="Anasasis: hum it, get a song" width="100%">
  </picture>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-ff6a13?style=flat-square" alt="MIT License"></a>
  <img src="https://img.shields.io/badge/Next.js-15-111111?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js 15">
  <img src="https://img.shields.io/badge/audio-Web%20Audio-111111?style=flat-square" alt="Web Audio">
  <img src="https://img.shields.io/badge/API%20keys-none-ff6a13?style=flat-square" alt="API keys: none">
  <img src="https://img.shields.io/badge/recordings-stay%20on%20device-ff6a13?style=flat-square" alt="Recordings stay on device">
</p>

<p align="center">
  <b>Hum it, get a song.</b><br>
  Hum a tune or beatbox a beat, and Anasasis turns it into a full song with a band. No instrument skills needed.
</p>

<p align="center">
  <a href="#how-it-works">How it works</a> ·
  <a href="#what-you-get">What you get</a> ·
  <a href="#run-your-own">Run your own</a> ·
  <a href="docs/setup.md">Setup guide</a> ·
  <a href="docs/GENRES.md">Genres</a>
</p>

<br>

## What is this

I built this so anyone can turn a tune in their head into a song, without playing an instrument.

You record up to 15 seconds of humming, beatboxing, or both. The app finds your beats, notes, tempo and key. It picks a band that fits (or you choose one) and builds a song of about 1 to 1.5 minutes around your idea.

Add words if you like, and they are sung on the notes you hummed.

## Why open source

There's nothing secret in it. No server, no API, no account, no keys.

The whole app is one static page: the interface and the audio engine, in plain JavaScript and Web Audio. Anyone can read it, fork it, and host their own copy.

## Caveats

- **The mic needs localhost or HTTPS.** Browsers block it anywhere else. Vercel gives HTTPS automatically.
- **Some in-app previews block the mic.** The browser preview inside Claude does. Test Sing it in Chrome or Edge.
- **15 seconds is the limit.** The song is built from that one short idea.
- **Not every sample is cleared for commercial use.** Some guitar samples are share-alike, and two sources have no licence recorded here. See [License](#license).
- **It's a hobby build.** One big `index.html`, no tests.

## How it works

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/how-it-works-dark.svg">
    <img src="docs/assets/how-it-works-light.svg" alt="You hum, the app finds notes and beats on your device, picks a band and builds a song" width="100%">
  </picture>
</p>

The only AI piece is Spotify's **Basic Pitch** model, run with TensorFlow.js. It turns humming into notes, on your device.

Both are stored in the repo, so nothing loads from a CDN at run time. If the model can't load, a built-in pitch tracker takes over.

| Step | What happens |
|---|---|
| Record | Up to 15 seconds from your mic, in the browser |
| Listen | Notes, beats, tempo and key from your recording |
| Band | One of 11 genre bands, picked to fit or chosen by you |
| Song | Song parts, fills and builds around your idea, played with instrument and drum samples |

## What you get

| | |
|---|---|
| **Sing it** | The main screen. Hum or beatbox, and get a full song with a band |
| **Lyrics** | Optional words, sung on the notes you hummed |
| **Play live** | Lead a band in 11 genres. Steer it with song-part pads, fills and stops |
| **From scratch** | Every song part from every genre in one place. Arrange your own song |
| **Change it** | Plain-language requests like "faster and darker" or "add a breakdown after the chorus", plus quick questions |
| **Fine-tune** | Key, tempo, mix and guitar tone, at the bottom of the page |
| **Song code** | A shareable code for your song |
| **Download** | Save your song as a WAV file |
| **Private by design** | Nothing you record leaves the device |

## Run your own

```bash
git clone https://github.com/soorajramplum-netizen/anasasis
cd anasasis
npm install && npm run dev    # http://localhost:3000
```

The [setup guide](docs/setup.md) covers the production check, deploying to Vercel, and re-downloading the samples.

## Files that matter

| File | What it holds |
|---|---|
| [`public/index.html`](public/index.html) | The whole app: interface and audio engine |
| [`next.config.ts`](next.config.ts) | Serves the page at `/`, sets mic permission and caching |
| [`public/sounds/`](public/sounds/) | Instrument and drum samples; `manifest.json` lists them |
| [`public/models/basic-pitch/`](public/models/basic-pitch/) | Basic Pitch model weights |
| [`public/vendor/`](public/vendor/) | Basic Pitch code and TensorFlow.js, kept locally |
| [`scripts/`](scripts/) | `fetch_sounds.py` and `fetch_guitars.py`, which downloaded the samples |
| [`docs/GENRES.md`](docs/GENRES.md) | How each genre band sounds |

## License

Code: MIT. Bundled third-party parts keep their own licenses:

| Part | Source | License |
|---|---|---|
| Basic Pitch 1.0.1 (code and model) | Spotify | Apache-2.0 ([`LICENSE`](public/vendor/basic-pitch/LICENSE)) |
| TensorFlow.js 4.22.0 | Google | Apache-2.0 |
| Real guitar and bass recordings | tonejs-instruments by Nicholas Brosowsky | CC-BY 3.0 (credit required) |
| HQ distortion, overdriven and muted guitars | MusyngKite soundfont | CC-BY-SA 3.0 (share-alike: check before any commercial release) |
| Other instruments | FluidR3 GM soundfont, via gleitz/midi-js-soundfonts | Not recorded in this repo. Check before reuse |
| Drum kits | Tone.js example drum samples | Not recorded in this repo. Check before reuse |

Fonts (Big Shoulders Display, Syne, DM Mono) load from Google Fonts and are not bundled.
