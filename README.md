# Tiny Meadow Tales calm voice engine (from 5 Dec 2026)

Use voice.py for ALL voice lines (long videos and mini-stories). It fixes the owner's complaint
that voices were rushed, ignored punctuation and words overlapped:

- every line is split at , ; : — . ! ? ... and each phrase is voiced separately;
- real pauses are inserted: comma 0.32 s, ; : — 0.42 s, . ! 0.68 s, ? 0.72 s, ... 0.95 s;
- each phrase gets a gentle 25 ms fade in/out (no clipped words);
- NO echo (the old aecho smeared words together);
- build_track() places each line strictly after the previous one ends (assert: never overlapping)
  and returns the real start/end time of every line: use those times for subtitles, lip-sync,
  camera cuts and music ducking. Never place lines at pre-planned times.

Setup: pip install --break-system-packages kokoro-onnx soundfile numpy scipy;
put kokoro-v1.0.onnx and voices-v1.0.bin in ~/kokoro (or set KOKORO_DIR).

    import sys; sys.path.insert(0, '<folder with voice.py>')
    import voice as V
    audio, times = V.build_track([
        dict(text="Once upon a time, in a quiet little meadow, lived a baby llama.", voice='bf_emma', speed=0.80, gap_after=1.0),
        dict(text="Mama? Mama, where are you?", voice='af_heart', speed=0.88, pitch=1.20, gap_after=0.8),
    ])  # 24 kHz mono float32; times = [(start_s, end_s), ...]

Check: total speech should be about 100-120 words per minute.
