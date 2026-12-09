SOUNDFONT GENERATION
====================

The ROM importer now runs these steps:
  1. Copy ROM into imported_roms/
  2. For GBA files, run gba_parsing.py to create an audio analysis report
  3. Extract embedded audio/configured PCM into imported_roms/extracted_audio/
  4. Build a SoundFont 2 file from supported WAV samples
  5. Save it in imported_roms/soundfonts/<ROM name>.sf2

New file:
  soundfont_builder.py - builds a standard RIFF SoundFont 2 (.sf2) file.

Supported SoundFont input:
  - WAV, mono or stereo
  - 8-bit or 16-bit uncompressed PCM

Optional sample mapping:
  Copy sample_manifest.example.json to:
    imported_roms/extracted_audio/sample_manifest.json

  Edit it to set the root MIDI note and key range for each WAV filename
  (the key may be the filename with or without .wav). Without metadata,
  every sample is assigned root note 60 and key range 0-127.

IMPORTANT:
A SoundFont packages samples into playable instruments; it does not decode
proprietary ROM audio. The current generic extractor can only produce WAV
files from complete embedded audio or manually configured PCM regions.
GBA M4A/Sappy compressed samples still require a game-specific decoder and
validated sample metadata before they can be included. WAVs are not extracted
from OGG/AIFF automatically by this SoundFont builder.
