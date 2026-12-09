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
| `<FR-1>` | `<one line>` | `#<n>` | `<branch>` | `<test name or "manual">` | not started / in progress / done |
| FR-4 | List items expiring within 7 days | #12 | `fr-4-expiring-list` | `tests/unit/list-expiring` | done |
| FR-7 | Add an item from the web form | #14 | `fr-7-add-item` | — | in progress |
| NFR-2 | First page paint under 2 s on 3G | #21 | — | — | not started |

## 3. Skeleton acceptance record

- **Date the skeleton first walked end to end:** `<YYYY-MM-DD>`
- **Commit that made it walk:** `<sha>`
- **CI run that proved it (URL):** `<link to the green run>`
- **One red build I caused on purpose, and the fix:** `<red run URL>` -> `<fix sha>`
- **Hops still stubbed, and when they get real:** `<list, with issue numbers>`
