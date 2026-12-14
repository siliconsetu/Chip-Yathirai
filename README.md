# Chip Yathirai lab content (staging for the GitHub repo)

One repository for all streams. Before the program, a release zip of this repo is downloaded and extracted on the hub laptop and the USB drives for offline use.

| Folder | Owner | Contents |
|---|---|---|
| `shared/` | CY thread | `model.json` and `build_model.py` (single schedule source), A3 timetables, flow charts |
| `hub/` | FE thread | Offline activity hub (`hub.py`, `static/`); its activity files are in `mentor/hub/content/` |
| `cy/` | CY thread | Common sessions: `decks/` (anchor and session decks), `labs/` (doorbell spec, RTL, testbenches, synthesis config), `guides/` (lab guides) |
| `fe/` | FE thread | Front End: `decks/`, `labs/` (CPU8 RTL and testbenches), `guides/` |
| `crucible/` | FE thread | Crucible pilot units (e.g. `chipyatra_doorbell`, which reads `cy/labs/doorbell` in place: keep those paths stable) |
| `pd/` | PD thread | Physical Design: `decks/`, `labs/` (cpu8_pd configs, SDC), `guides/`, install plan |
| `mentor/` | all | **Mentors only.** Demo scripts, reference solutions, answer keys, hub activity files, pilot and Lab 6 tools. Index: `mentor/README.md` |

Rules
* Everything mentor-only lives in the top-level `mentor/` folder, laid out by stream (`mentor/cy`, `mentor/fe`, `mentor/pd`, `mentor/hub`). No student folder has a `mentor/` subfolder, and no student script depends on `mentor/`.
* Student copy = this repo without `mentor/` (`Chip-Yathirai_repo.zip`). Mentor copy = the full repo (`Chip-Yathirai_repo_MENTOR.zip`). Later, `mentor/` becomes a private repo linked as a submodule.
* CY Lab 1: the student `cy/labs/doorbell/01_rtl/bcd_counter.v` and `seg7_decoder.v` are gate-level netlists, so the answers are not readable but every script still runs. The readable versions are in `mentor/cy/doorbell/lab1_solution/`.
* FE Lab 9: the support files students need (`cpu8_if.sv`, `tb_top.sv`, UVM 2020-3.2) are in `fe/labs/cpu8/tb/uvm/`.
* SCL 0.8 um PDK files are never committed (NDA). Mentor demos use the mentor's own setup.
* Large binaries (Docker images, PDK tarballs) go on the USB kit, not in git.
* PD Lab 6: `broken_drc_lvs/` is made on a LibreLane laptop with `mentor/pd/tools/make_lab6_broken.sh`; the key (`broken_drc_lvs_KEY/`) stays with mentors. Git ignores both.
