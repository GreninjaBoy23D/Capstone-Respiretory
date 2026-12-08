# Technical Specification — ROM to Sample Converter

Version: v0.1   
Date: 2026-10-02   
Author: Kevin Xiong   
Status: Built & Deployed Release

Requirements baseline this design satisfies: docs/requirements.md <version>

## 0. Overview
This is the ROM to SoundFont Converter, a tool used to create SoundFont files (SF2) using a video game's ROM file (using a main CMD file and Python files). A user imports the ROM file from their computer's storage by pasting the path of the file into the tool. ROM files include the likes of GBA, NES, DS, N64, and more. The tool then locates and extracts audio samples from the ROM file into a WAV format. 

A user will be able to preview those samples and rename them as they please. When the editing of the samples is ready, the user packages the samples into a SoundFont file. The system automatically exports the SoundFont file to the user's device, allowing them to use it in digital music. Currently, the project works only on PC and Laptop devices; a mobile version is not planned.

## 1. Purpose and Scope
This system converts samples into a SoundFont file from a game's ROM file. It uses game ROM files that users import into the tool to extract samples. The tool goes through the ROM's internal files to locate the samples in order to extract it to the tool. A user can be able to edit the name of the sample and be able to play the sample in a test. The user can convert these samples into a packaged SoundFont file, and export it to their computer file storage.

In scope: FR-001, FR-002, FR-003, FR-005, FR-006, FR-007, FR-008

Out of scope: Since this tech specification is focused on extracting samples from ROM files, converting the samples into a SoundFont will be unavailable for this part of the tool.

## 2. System Context (Level 1)
| External actor / system | What it does with us | Protocol | If it is unavailable |
|---|---|---|---|
|The User|The one who calls the system and views progress on it. |Wants to convert a ROM file into an SF2 file.|The tool won't have clear instructions on what to do.|
|The Tool|The one receiving the calls of the User|Responsible for the ROM to SF2 conversion|The User won't be able to use the tool to convert ROMS to SoundFont.|

## 3. Containers (Level 2)
| Container | Responsibility (one sentence) | Technology | Runs where | Holds secrets? |
|---|---|---|---|---|
|API Service|The interface of the tool that opens up a Command Prompt-like tab when you open up the app from your file folder of the tool. |Command Prompt|A Command Prompt dedicated to the tool (located in the computer files itself). |No|

## 4. Components (Level 3 — for the container with the hard part only)
| Component | Responsibility (verb first) | Owns (state) | Depends on | Serves (req IDs) |
|---|---|---|---|---|
|Import Manager|Manages the imported file|The imported ROm file from the user|The file the user imports|FR-001|
|Sample Extractor|extract samples|ROM file|navigating the ROM file|FR-001, FR-002|

## 5. Interface Contracts
One block per interface serving a Must requirement. Eight facts each.

### ROM Loader                                         (serves FR-1)
|Facts|Answers|
|---|---|
|Purpose|Loads up the imported ROM file onto the tool.|
|Auth|User input required; 401 if importing a non-compatible ROM file or other files.|
|Request|ROM file, ROM size, and Platform/Console type|
|Success|200: ROM file detected.|
|Errors|401: Incompatible file type; 404: Unable to import ROM.|
|Idempotency|After an error occurs, the client is requested by the tool to press any key to close the tool for a new session.|
|Side effects|Analyzes the ROM file to make sure it is part of the compatible list before confirming it as compatible.|
|Limits|ROM detection to 2- 10 minutes minimum per session.|

### ROM Extractor                                      (serves FR-1, FR-2)
|Facts|Answers|
|---|---|
|Purpose|Navigates through the imported ROM file to extract audio samples.|
|Auth|imported ROM required; 404 Samples not found.|
|Request|ROM File path, Sample path, Audio Samples|
|Success|200: Extracted samples.|
|Errors|404 Samples not found.|
|Idempotency|After an error occurs, the client is prompted by the tool to press any key to close the tool for a new session.|
|Side effects|Navigates through the ROM's internal files, and extracts the audio samples from the ROM|
|Limits|ROM navigation and extraction to 3- 10 minutes minimum per session.|

## 6. Data Model
### Entity: Sample Editor                              (serves FR-5, FR-6)

Purpose: An editor for the extracted audio samples
|ID|Type|NULL/NOT NULL|Constraints|
|---|---|---|---|
|name|text|NULL|---|
|sample_rate|integer|NULL|---|
|channel|uuid|NOT NULL|---|
|loop_point|uuid|NOT NULL|---|
|key_range|uuid|NULL|---|

Invariants     

I1 - Sample Data is preserved; Extracted PCM data corresponds exactly to the identified ROM sample data, unless an explicitly configured transformation is applied.

I2 - Every instrument references valid samples; No instrument, preset, or region references a nonexistent sample.

I3 - Samples have valid boundries; start_offset >= 0 and start_offset + length <= ROM_size.

Relationships  household 1 ──< item >── 0..1 product

Volume         ~200 rows/household · 6 households · ~50 new rows/week

## 7. Sequence Flows
### Flow 1 — A Successful or Value-Creating Flowed conversion.                
Numbered steps with participants and data.
| Step | What can go wrong | System behavior | User sees |
|---|---|---|---|
|1: The User|The User dosen't respond|Revolves around the Users input| Insert ROM file to Import|
|2: ROM Process|A ROM may not be able to import if incompatible or something goes wrong with the program|The user imports the ROM file into the Converter|The user sees that the ROM has been imported and is proceeding to extract the samples.|
|3:The Extraction|The Conversion will stop due to a non-existent path to the sample files or a failed extraction of the samples.|The system decompiles the ROM file, going to the path where the audio samples are located, and extracts the samples from the ROM.|The user sees a loading message for the extraction of the sample data|
|4: SoundFont Generation|Soundfont cannot generate with the provided samples|The tool compiles the mapped Samples into a SoundFont file|Compiling SoundFont...|
|5:|The Compatibility|The list of compatible ROMS|---|
### Flow 2 — The conversion will be uncertain or have dangerous data.
### Flow 3 — The conversion cannot be completed.

## 8. Error Handling and Edge Cases
| Category | Policy |
|---|---|
|File Error|If a file is not detected or has a problem opening, stop the conversion or process and report the problem|
|Unsupported File | Reject the file by saying it's unsupported |
|Extraction Errors|Skip the sample or abort|
|Invalid SoundFont structure|Validate the SoundFont|

For every call that leaves this process:
| Call | Timeout (s) | Retries + backoff | Fallback | User is told? |
|---|---|---|---|---|

Edge-case register (12+ entries; these become tests in Week 11):
| # | Edge case | Expected behavior |
|---|---|---|

## 9. External and Nondeterministic Dependencies
For an AI component, the prompt contract: purpose, inputs, privacy rule, prompt
template path in this repo, model identifier + date verified, parameters, output
schema + validator, behavior on invalid output, token/latency/cost budget with a
hard cap, the non-AI fallback, and the logging + retention rule.
For any other third party: what you call, cost, limits, behavior when it is down.
| Fact | Value | Source URL | Date checked |
|---|---|---|---|

## 10. Traceability
| Requirement | Priority | Component(s) | Interface(s) | Flow |
|---|---|---|---|---|
Every Must requirement appears here. Every component appears at least once.

## 11. Open Questions and Design Risks
| # | Open question | What it blocks | Owner | Decide by |
|---|---|---|---|---|
An open question with a blocker, an owner, and a date is professional.
An unmarked hole is a landmine.

## 12. Change Log for This Document
| Version | Date | Change | Why |
|---|---|---|---|
|V 0.9|11-20-2026|Canidate Release of the Tool|---|
|V 1.0|11-27-2026|Added NDS Compatibility, Previewing and Renaming Samples, Fixed audio_regions.json|---|
