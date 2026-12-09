# ROM to SoundFont Converter - Onboarding Guide
Welcome to the ROM to SoundFont Converter. This guide explains how to set up the project, and create your own SoundFont.

# The Application:
1. Imports ROM file into imported_roms/
2. Runs an additional inspection for the ROM's console type (such as GBA or NDS).
3. Extracts the recognized WAV files, and PCM regions that are configured in audio_regions.json.
4. Optionally lets a user rename and preview these extracted samples.
5. Builds a SoundFont file from the samples.

# Requirments:
Windows
Python 3
Legally obtained ROM file you are authorized to use.
A compatible WAV sample for testing SoundFont generation.

# Layout:
AUDIO_EXTRACTION_README.txt - Additional extraction notes

audio_extractor.py - Extracts audio and configures to PCM regions.

audio_regions.example.json - Template for manually configuring PCM.

extract_samples.py - Backwards-compatible wrapper for audio_extractor.py

gba_parsing.py - Parsing for GBA, instpects GBA audio engine and canidate data.

gba_samples.py - Exports the manually configurated GAB PCM samples.

import_rom.py - Main import and processing workflow

nds_parsing.py - Inspects Nintendo DS SDAT archive structures

rename_samples.py - Renamed the extracted WAV files.

ROM to Soundfont Converter.cmd - Windows Launcher

sample_manifest.example.json - Template for SoundFont pitch, key-range, and loop metadata.

sample_preview.py - Opens extracted WAV samples for preview on Windows

soundfont_builder.py - Builds the SoundFont file from the audio samples.

SOUNDFONT_README.txt - Additional SoundFont notes

# Definitions:
Soundfont	- A file format that uses sample-based synthesis to play MIDI files, commonly identified by the SF2 file extension

ROM	- A file that contains data from a read-only memory chip, often from video game cartiriges/discs.

MIDI - A Musical Instrument Digital Interface, it is an interface that connects to a wide variety of digitial music for playing, editing, and recording music.

# How to Use
1. Open up the ROM to SoundFont Folder.cmd file to start
2. You are prompted to import a ROM file. To import a ROM, copy the path of your ROM file, and paste it on the tool (Note: you need to have the ROM file downloaded before opening this tool to import it).
3. Wait for the ROM to extract the audio samples. You are prompted to choose whether or not to Rename a sample, press y (for yes) or n (for no) to decide.
4. If you said yes, use the number keys to select an instrument you want to rename. You can rename it anything you want.
5. After optionally renaming the sample, you are prompted to choose whether to preview a sample. Just like choosing to rename a sample, press y or n to proceed.
6. If you said yes, use the number keys to preview a sample.
7. After optionally previewing a sample, the SoundFont is created. go to imported_roms/soundfont to see your SoundFont
