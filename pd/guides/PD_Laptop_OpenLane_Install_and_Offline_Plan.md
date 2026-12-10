# PD stream: OpenLane on student laptops (install and offline plan)

Draft, 8 Dec 2026. For Hall-PD, about 52 students, 1 laptop per 2 students (about 26 laptops), plus 2 spare mentor laptops.

## 1. What to install

OpenLane 2 is now maintained as **LibreLane**. It has the same flow and the same JSON config style. The PD labs will use LibreLane with the **Sky130A** PDK (`sky130_fd_sc_hd` cells), KLayout to view layouts, and Magic and Netgen for DRC and LVS. All of these tools ship inside LibreLane's environment.

| Laptop OS | Path we use | Why |
|---|---|---|
| Windows 10 (2004+) / 11 | WSL2 + Docker Desktop + `pip install librelane`, run with `--dockerized` | This is the officially documented path, and the same image runs everywhere |
| Windows with 8 GB RAM, if Docker is too slow | WSL2 + LibreLane AppImage | A single file, so it is easy to copy offline. Doesn't need Docker |
| macOS 15+ | Docker Desktop + pip, `--dockerized` | Same image |
| Ubuntu 22.04+ | Docker + pip, `--dockerized` (or the AppImage) | Same image |

**Minimum laptop:** 4 cores, 8 GB RAM. 16 GB is recommended. Leave about 25 GB free on the C: drive (WSL stores everything there). That covers the LibreLane image (a 1.5 GB download, about 5 GB unpacked), the Sky130 PDK (about 2 to 3 GB), Docker Desktop (about 3 GB) and run folders (about 2 GB). The pilot will confirm it.

**Python:** LibreLane 3.0.17 needs Python 3.10 to 3.13 for a ready-made install. On Python 3.14, install `python3-dev build-essential` first, or create the environment with uv and Python 3.12.

**Smoke test:** `python3 -m librelane --dockerized --smoke-test`. It downloads Sky130 on first run and must pass before Day 0.

## 2. Timeline

Day 0 has only one hour, which isn't enough time to install WSL2 and Docker. So:
1. **T-10 days:** Pilot on one Windows and one macOS laptop. Fix the LibreLane version and the PDK version, and record download sizes and run times for the CPU8 core.
2. **T-7 days:** Send the install kit (this page, plus a one-page checklist). Students install at home or in the college lab with internet, and run the smoke test.
3. **Day 0 (1 hour):** The tech POC checks each PD laptop. The smoke test passes, the CPU8 core runs to GDS, and KLayout opens it. Any laptop that fails uses the offline kit (section 3), or its pair moves to a working laptop.

## 3. Offline fallback kit (USB drives and GitHub release zip)

Everything below is also stored in GitHub. The zip is extracted before the program starts.

| Item | How it is made |
|---|---|
| LibreLane Docker image | `docker save <librelane image:pinned tag> -o librelane.tar`, then on the laptop `docker load -i librelane.tar` |
| LibreLane AppImage | Download the pinned release file |
| Python wheels | `pip download librelane==<pinned> -d wheels/`, then install with `pip install --no-index -f wheels librelane` |
| Sky130A PDK | Tar the PDK cache from the pilot laptop after the smoke test (the ciel PDK root, default under the home folder), then untar on the target |
| PD lab pack | `cpu8_pd/`: the CPU8 core RTL (from FE/cpu8, unchanged), `config.json` per lab, SDC, lab guides, solution runs (mentor only), the PD-T1 layout |
| Windows installers | WSL2 Ubuntu image, Docker Desktop installer, KLayout installer (for viewing outside Docker) |

Plan on 4 to 6 USB drives (64 GB) passed around in the hall, plus a copy on the activity-hub laptop.

## 4. Case-study design

The **CPU8 core** (`cpu8_core.v`, about 71 flip-flops and 215 gates) is hardened on Sky130. The 256-byte RAM stays outside, and its bus is brought out as pins. The design is small, so a full run takes minutes on a laptop. Each lab tightens the clock or the floor plan so that timing, congestion and clock-tree effects show up.

## 5. Open points

* Pin the LibreLane and PDK versions after the pilot.
* Confirm the college laptop lab policy: are WSL2 and Docker allowed on lab machines?
* Does the SCL 0.8 um mentor demo run on Bharath's own setup? (NDA, so it is not in the kit.)

Sources: [LibreLane installation](https://librelane.readthedocs.io/en/latest/installation/index.html), [LibreLane Docker on Windows](https://librelane.readthedocs.io/en/latest/installation/docker_installation/installation_win.html), [LibreLane on GitHub](https://github.com/librelane/librelane).
