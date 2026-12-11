# Chip Yathirai lab content (staging for the GitHub repo)

One repository for all streams. Before the program, a release zip of this repo is downloaded and extracted on the hub laptop and the USB drives for offline use.

| Folder | Owner | Contents |
|---|---|---|
| `shared/` | CY thread | `model.json` and `build_model.py` (single schedule source), A3 timetables, flow charts |
| `hub/` | FE thread | Offline activity hub (`hub.py`, `static/`, `content/*.json`) |
| `cy/` | CY thread | Common sessions: `decks/` (anchor and session decks), `labs/` (doorbell spec, RTL, testbenches, synthesis config), `guides/` (lab guides) |
| `fe/` | FE thread | Front End: `decks/`, `labs/` (CPU8 RTL and testbenches), `guides/` |
| `crucible/` | FE thread | Crucible pilot units (e.g. `chipyatra_doorbell`, which reads `cy/labs/doorbell` in place: keep those paths stable) |
| `pd/` | PD thread | Physical Design: `decks/`, `labs/` (cpu8_pd configs, SDC), `guides/`, install plan |

Rules
* Solution files and answer keys are kept out of student folders. They go in `*/mentor/`, which is left out of the student zip.
* SCL 0.8 um PDK files are never committed (NDA). Mentor demos use the mentor's own setup.
* Large binaries (Docker images, PDK tarballs) go on the USB kit, not in git.
* The hub's `content/*.json` files hold answer keys, which the server needs. Keep `hub/content/` out of the student zip and copy it only to the hub laptop.
* PD: `pd/labs/cpu8_pd/mentor/` is mentor-only (pilot answers, Lab 6 broken-run key).
