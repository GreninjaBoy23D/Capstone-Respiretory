# Handoff Guide — ROM to SoundFont Converter


## 0. Thirty-second orientation

**What it is:** A tool that can be used to import a video game ROM and convert its audio samples into a SoundFont (a packaged digital instrument bank).
- **Who uses it:** Digital Music Composers/Creators
- **Status as of <date>:** v1.0.0
- **Deployed at:** Local Computer
- **Start here:** `ROM to Soundfont Converter.cmd` to run it, `docs/architecture.md` to understand it,

## 1. Day one — get it running (target: under 30 minutes)

| Step | Command | Expected result | If it fails |
|---|---|---|---|
| 1 | `git clone https://github.com/GreninjaBoy23D/Capstone-Respiretory.git` | <n> files | — |
| 2 | `python -m pip install --upgrade pip` | ends with `<exact success line>` | <the one likely cause> |
| 3 | `copy audio_regions.example.json audio_regions.json` | `.env` filled from `.env.example` | see §3 for who owns each key |
| 4 | `python import_rom.py` | <exact output or URL> | see `docs/runbook.md` §<n> |
| 5 | `python -m compileall -q .` | <n> tests pass in <n>s | — |

## 2. Week one — a ramp that ends in a merged change

1. **Read** `docs/architecture.md` (20 min) and the ADR index in `docs/adr/`.
2. **Trace one request** end to end: Files in order: import_rom.py → nds_parsing.py/gba_parsing.py → audio_extractor.py → rename_samples.py → sample_preview.py → soundfont_builder.py.
3. **Fix the starter issue:** <#issue> — small, real, has acceptance criteria, and
   touches <n> files. It is labeled `good-first-issue` on purpose.
4. **Ship it:** branch, test, open a pull request, watch CI, merge, tag if needed.

## 3. Accounts, keys, and who pays for what

| Thing | Where it lives | Currently owned by | Cost | Rotation / transfer step |
|---|---|---|---|---|
| Source repository | Local Computer | Computer Owner | Free | Transfer ownership, then re-add CI secrets |
| Deploy target | Windows Command Prompt | Computers Owner | None | |
| Database | imported_roms | ROM to Soundfont Converter | extracted audio, audio reports, imported ROMS, soundfonts | Backups: Folder Generated after importing a ROM |

## 4. Landmines — things that will bite you

1. Game-Specific Audio Extraction
2. Incorrect or Missing PCM Configuration
3. SoundFont contains samples from the wrong ROM
4. Missing dependancies and deployment configuration
5. SoundFont produces the incorrect instruments.
