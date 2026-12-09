ROM AUDIO EXTRACTION
====================

1. Run Skeleton.cmd or run: python import_rom.py
2. The importer copies the ROM into imported_roms/.
3. Audio extraction runs automatically and writes files to extracted_audio/.
4. The extractor recognizes complete embedded WAV, AIFF and Ogg streams.
5. To export raw PCM data, make a copy of audio_regions.example.json named
   audio_regions.json in the same folder as import_rom.py. Replace the example
   offset/length/rate/format with values verified for the specific ROM.

IMPORTANT LIMITATIONS
---------------------
A ROM is not necessarily a container of ready-made audio files. Many games
store audio as sequences, instrument/sample tables, compressed ADPCM, or custom
formats. A generic byte scan cannot safely determine the sample boundaries,
sample rate, or codec. In particular, the current GBA parser finds M4A markers
and candidate song/voicegroup pointers; it does not decode the M4A music engine.
The new extractor therefore exports only recognized complete embedded files
and explicitly configured PCM regions. It will not label arbitrary ROM bytes
as playable audio.

SoundFont creation is now integrated into import_rom.py. See SOUNDFONT_README.txt.
