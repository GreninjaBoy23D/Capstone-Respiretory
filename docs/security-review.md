| # | Area | The question to answer | Evidence | Finding | Disposition |
|---|---|---|---|---|---|
| 1 | **Secrets** | Is any credential in the repository, in its history, in a log, or in a screenshot? | 	Scanned Python files, configuration files, and project metadata. | | Needs Cleanup |
| 2 | **Input** | Does every externally supplied value get validated and safely parameterized before it reaches a query, a shell, a path, or a template? | import_rom.py, audio_extractor.py, gba_parsing.py, nds_parsing.py, soundfont_builder.py. | | Needs Improvment |
| 3 | **Authentication** | Can a request act as a user without proving it is that user? Are sessions and password storage handled by a maintained library rather than by you? | import_rom.py | | N/A |
| 4 | **Authorization** | For every object a user can name, is ownership checked *server-side* on every request — not just hidden in the UI? | Local file operations in import_rom.py and extraction modules. | | N/A |
| 5 | **Transport & storage** | Is traffic HTTPS end to end? Is anything sensitive stored that you do not actually need? | ROM import, extraction directories, JSON reports, and SoundFont output. | | Review |
| 6 | **Dependencies** | Does any direct or transitive dependency carry a published advisory? Which, and what did you do? | Project import states and directory | | No dependancies found |
| 7 | **Errors & logging** | Do error responses leak stack traces, queries, paths, or tokens? Do logs contain secrets or personal data? | import_rom.py, audio_extractor.py, sample_preview.py. | |  Needs Improvment |
