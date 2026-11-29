# Vendored libraries (kept in the project so nothing loads from outside at run time)

- `tf.min.js`: TensorFlow.js 4.22.0 (Google, Apache-2.0), from npm `@tensorflow/tfjs/dist/tf.min.js`.
- `basic-pitch/`: Spotify Basic Pitch 1.0.1 (Apache-2.0, see `basic-pitch/LICENSE`), ES module files from npm `@spotify/basic-pitch/esm`.
  Two edits: TensorFlow.js comes from `window.tf`, and the unused MIDI-file export import is removed.
- Model weights: `../models/basic-pitch/` (same package).
