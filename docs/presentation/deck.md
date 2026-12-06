<img width="1753" height="291" alt="image" src="https://github.com/user-attachments/assets/305d05d9-c5e9-40f9-ba0a-74c2acd8e477" /># Deck Skeleton — 20 Slides for 30 Minutes

Copy into your repository as `docs/presentation/deck-outline.md`, build from it, then export the
finished deck to `docs/presentation/deck.pdf`. Twenty-two slides is the ceiling. Twenty is the target.

| # | Slide | The one thing on it | Sourced from |
|---|---|---|---|
| 1 | Title | ROM to Soundfont Converter, Kevin Xiong, Create a Digital Instrument package using Video Game ROMS, 12/3/2026 | — |
| 2 | What it is | This application lets users extract a game's ROM file and convert their instruments into a packaged SoundFont (SF2) format. | `docs/requirements.md` §1 |
| 3 | The problem | "For one that will takes ROMS and turn them into Soundfonts. the problem is that if youre taking the sounds from a specific ROM, and converting them, it may lead to potential copyright issues, and people wouldnt be able to show thier own products if they use copyrighted sound files." | Week 2 charter |
| 4 | Who it is for | Derek is a new, upcoming game composer who wants to use a video game soundfont in their music. A way to get a raw soundfont by using a ROM of an N64 game. Composers like Tee Lopes and RESOFORCE use soundfonts from games as a part of their music. Other independent content creators make covers of songs using these soundfonts. | `docs/requirements.md` personas |
| 5 | What I committed to | Five MUST Requirments: FR-001, FR-002, FR-003, FR-007, and FR-008 | requirements + MoSCoW |
| 6 | What I cut, on purpose | Automatically Looping Samples – Time used to build the tool itself. Multiple ROM Files in one SounFont – Won’t allow you to import multiple ROM files to create your own custom SoundFont (As stated in FR-004. Categorizing Instruments By Music Groups (such as Woodwinds, Brass, or Drumsets) – Won’t group samples categorically when the SoundFont is made (As stated in FR-009) | change log |
| 7 | Architecture | Step 1 - The User Input, Step 2 - The ROM Processing, Step 3 - The Sample Extraction, Step 4 - SoundFont Generation | `docs/architecture.md` |
| 8 | The data model | file-data-access - import the ROM file into the tool (FR-#1 #2 NFR-#2) , compatible-roms - detect the imported ROM and make sure its compatible with the tool (NFR-#4) , audio-extraction - extract the audio samples from the ROM files (FR-#2) , sample-format - Format the audio samples in to MIDI range (FR-#3) , soundfont-conversion - generate a SoundFont using the samples extracted from the ROM (FR-#8) , error-handling - handle the error while still being able to function when it occurs (FR-#11) | technical specification |
| 9 | Decision 1 | The converter can import the ROM for its use in SoundFont Conversion using a file path that leads to it. | `docs/adr/0001-*.md` |
| 10 | Decision 2 | For a ROM to SoundFont converter, it needs to have a list of compatible ROM files for it to be able to extract samples from.  | `docs/adr/0002-*.md` |
| 11 | The hard part | PCM configuration files & Creating the Skeleton and Building off it | hours log + defect log |
| 12 | Demo agenda | How it Imports a ROM file, how the tool extracts the audio samples, and how it generates the SoundFont | demo script |
| 13 | **DEMO** | Black slide, or a static screenshot. Do not present *through* it. | — |
| 14 | Verification | Importing ROMS: Importing from File Path is successfull, Identifies file type. Compatibility: Able to detect compatible files, tested with an earlier prototype (able to parse GBA files only) with a NDS file. Audio Extraction: Tested in an earlier version, fixed for the final. SoundFont Generation: Release Version Successful Conversion. | test results |
| 15 | Defects | DEF-001: Renaming does not update external sample metadata or manifests that reference the original filename. DEF-002: Invalid or incorrectly structured PCM configuration files can cause extraction failures. | `docs/defect-log.md` |
| 16 | Non-functional evidence | NFR-REL-04 Satisfied – Imported incompatible file, gets error message and returns to Import. NFR-ACCS-05 Satisfied – Release 1.0 is ready on release as a ZIP file. | NFR test results |
| 17 | What did not get done | More Compatibility with other console ROM files - This first version only has two compatible ROMs that can have their samples extracted. | backlog + change log |
| 18 | Hours, honestly | Planned: 240 Hours of Active Development, 60 Hours on Construction.Reality: 48 Days of Development,18 Days of Development in the Release (Around 3-4 Hours of Work per day). Around 200-220 Hours of Active Development on Capstone, 20 Hours on Research.| hours log |
| 19 | If I had 240 more hours | Fleshed out audio_regions.json to include dedicated game ROMS. More ROM file types available to have samples extracted. Implementing Drumsets.| `docs/handoff.md` |
| 20 | Questions | Contact + repository URL. Leave it up during Q&A. | — |

**Back-pocket slides (21+, never shown unless asked):** the full requirements table, the traceability
matrix, the risk register with what actually fired, the AI-usage summary, the deployment diagram,
the one algorithm you are proud of, the license inventory.

---

## Slide craft — the bad version and the good one

**BAD (slide 9 — a decision slide that defends nothing):**

```
Technology Choices
- We chose a modern, industry-standard stack
- React was selected for its powerful ecosystem and great developer experience
- SQLite was chosen because it is lightweight and easy to use
- Overall the architecture is scalable, maintainable, and follows best practices
```

Four bullets, thirty-eight words, zero decisions. "Modern," "powerful," "best practices," and
"scalable" are words that survive any project, which means they describe none. A committee cannot
ask a follow-up question about this slide, so they will ask about something else — and you will
have spent forty seconds buying nothing.

**GOOD (slide 9 — the same choice, defended):**

```
ADR-0003 — SQLite, not Postgres

Chose:      SQLite, single file, shipped in the repo
Rejected:   Postgres — needed a server my $0 hosting tier does not include
Because:    max 4 concurrent users (NFR-04); one writer is enough
Costs me:   no concurrent writes; migration is a real project if usage grows
Evidence:   load test at 4 users, p95 = 180 ms  (docs/tests/load-2026-11-08.md)
```

Five lines, one decision, one rejected alternative, one constraint, one honest cost, one measurement
they can check. This slide *invites* the follow-up question — and you already know the answer.

---

## Rules for every slide in the deck

- **One idea per slide.** If you need "and," you need two slides or one fewer idea.
- **Seven words per bullet, six bullets maximum.** Prose belongs in your mouth, not on the wall.
- **24 pt minimum body text**, 30 pt or larger for anything that matters. Stand six feet back from
  your own laptop; if you cannot read it there, the back row cannot read it at all.
- **Dark text on light background**, or the reverse — high contrast either way. Do not trust a
  projector's color. See the W3C's accessibility guidance: https://www.w3.org/WAI/
- **Every number carries its source** in small text: the file it came from, and the date.
- **No animations, no build-ins, no transitions.** They cost time and break in exported PDFs.
- **Export to PDF and present from the PDF.** Fonts travel; slide software does not.
