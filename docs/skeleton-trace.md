# Walking Skeleton Trace

---

## 1. The request path

One row per hop. "Real" means the production component, not a stub, a mock, a
hard-coded fixture, or a `TODO`. A hop that is not real is a bone that is missing.

| # | Hop | Component in my system | Real? | Evidence |
|---|---|---|---|---|
| 1 | Client | Run in the File Folders of the Project that is downloaded on a users Computer | yes | `<how you know>` |
| 2 | Route | When downloading the project, it can be chosen to be put in a specific folder in a users files | yes | |
| 3 | Service | A Command Prompt file that executes the Python Code | yes | |
| 4 | Data store | imported_roms folder created after importing a ROM file | yes | |
| 5 | Response | Extract Audio Files & Convert to SoundFont | yes | |
| 6 | Rendered | A success line that shows you that you have created the SoundFont | yes | |
| 7 | External integration | stubbed | stub | |

**Missing bone (the next task):** `<name the first "no" above and the issue number>`

## 2. Requirement traceability

Every requirement identifier you baselined in Week 8 gets a row. A requirement
with no issue is a promise nobody is keeping.

| Req ID | Requirement (short) | Issue | Branch | Verified by | Status |
|---|---|---|---|---|---|
| `<FR-1>` | `<one line>` | `#<n>` | `<branch>` | `<test name or "manual">` | done |
| FR-1 | extract samples | #12 | `fr-1-extract-samples` | — | done |
| FR-11 | handle errors | #14 | `fr-11-handle-errors` | — | done |
| NFR-REL-04 | detect incompatible ROMS | — | — | — | done |

## 3. Skeleton acceptance record

- **Date the skeleton first walked end to end:** `<2026-10-20>`
- **Commit that made it walk:** `<sha>`
- **CI run that proved it (URL):** `<link to the green run>`
- **One red build I caused on purpose, and the fix:** `<red run URL>` -> `<fix sha>`
- **Hops still stubbed, and when they get real:** `<list, with issue numbers>`
