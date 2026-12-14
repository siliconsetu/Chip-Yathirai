# Pilot OpenLane (LibreLane) run on your laptop (Windows + WSL)

This runs every PD lab configuration, plus the FE Lab 4/5 base run and the FE Lab 7 logic depth, on the CPU8 core with Sky130, and collects the expected results. Plan on about 1 hour of setup, mostly downloads. The run time is unknown until this pilot; we expect minutes per run for a design this small.

You already have WSL (Ubuntu) with Crucible. Everything below goes in that same Ubuntu, unless a step says "Windows".

## 1. Docker (once)
1. **Windows:** install Docker Desktop. During setup, tick **Use WSL 2 instead of Hyper-V**.
2. Docker Desktop → Settings → General: tick **Use the WSL 2 based engine**. Then Settings → Resources → WSL Integration: turn on your Ubuntu distro. Apply and restart.
3. **Ubuntu:** check it with:
   ```bash
   docker run hello-world
   ```
   If you get "permission denied", run `sudo usermod -aG docker $USER`, close Ubuntu, reopen it and try again.

## 2. LibreLane (once)
Use a separate Python environment, so it can't disturb Crucible:
```bash
sudo apt-get update && sudo apt-get install -y python3-venv python3-pip git
python3 -m venv ~/ll && source ~/ll/bin/activate
pip install librelane==3.0.17
python3 -m librelane --dockerized --smoke-test
```
The smoke test downloads the LibreLane image (several GB) and the Sky130 PDK, then runs a tiny design. **It must end with a success message.** Write down how long the download and the run took.

Later sessions only need `source ~/ll/bin/activate`.

**If pip fails with `Failed building wheel for lln-libparse` / `Python.h: No such file`:** your Ubuntu has Python 3.14, and the helper package only has ready-made builds up to 3.13. Run `sudo apt-get install -y python3-dev build-essential` and repeat the pip install. If that still fails, use Python 3.12 for LibreLane only: install uv (`curl -LsSf https://astral.sh/uv/install.sh | sh`), then `rm -rf ~/ll && uv venv --python 3.12 ~/ll && source ~/ll/bin/activate && uv pip install librelane==3.0.17`.

## 3. Get the lab pack
Work in the Linux home folder, **not** `/mnt/c/...`, because the Windows drive is much slower.
```bash
cd ~
git clone https://github.com/<your-account>/Chip-Yathirai.git     # or unzip the release zip here
cd ~/Chip-Yathirai/pd/labs/cpu8_pd/configs
```

## 4a. First: one Doorbell run and one CPU8 run, stage by stage
Each run goes through 8 marked stages and **waits for Enter** after each one. After every stage the script prints the exit code, the time taken, the key numbers so far (cells, area, setup/hold slack, skew, wirelength, DRC, LVS) and the step folders that hold the reports. Type `q` and Enter to stop.
```bash
# in Ubuntu: go to the folder FIRST (the container opens in the folder you start it from)
cd ~/Chip-Yathirai/mentor/pd/tools
source ~/ll/bin/activate
python3 -m librelane --dockerized
```
Inside the container, type one command at a time. Don't paste comments: the container shell treats `#` as text, and `~` doesn't point to your home there.
```
bash stepwise_pilot.sh doorbell
bash stepwise_pilot.sh cpu8
```
| Stage | What runs |
|---|---|
| 1 | Lint, synthesis, pre-layout timing |
| 2 | Floor plan and power grid |
| 3 | Placement (global, IO, detailed) |
| 4 | Clock tree synthesis and post-CTS timing |
| 5 | Routing (global, antenna repair, detailed) |
| 6 | Fill, parasitics, post-route timing, IR drop |
| 7 | GDS stream-out and DRC (Magic, KLayout) |
| 8 | LVS and sign-off checks |

The logs go to `mentor/pd/tools/stepwise_doorbell.log` and `mentor/pd/tools/stepwise_cpu8.log`, with every stage between `### STAGE` and `### END STAGE` lines. If a stage fails, the script stops there. Send that log.

## 4b. Then: the full pilot (one command)
```bash
# in Ubuntu:
cd ~/Chip-Yathirai/pd/labs/cpu8_pd/configs
source ~/ll/bin/activate
python3 -m librelane --dockerized
```
Inside the container:
```
bash ../../../../mentor/pd/tools/run_pilot.sh 2>&1 | tee pilot_log.txt
```
The script runs these 8 jobs and prints the time each one took:

| Tag | Config | Stops at | Checks |
|---|---|---|---|
| p_base | base.json | full flow | Baseline for PD Labs 4 to 7 and FE Labs 4 and 5: route DRC 0, LVS match, positive slack |
| p_l1_fast | lab1_fast.json (4 ns) | STA pre-PnR | **Setup should fail** (negative WNS) |
| p_l1_delay | lab1_fast_delay.json | STA pre-PnR | More area than p_l1_fast, and better WNS |
| p_l2_tight | lab2_tight.json (70%) | Power grid | Smaller core |
| p_l2_pins | lab2_pins.json | Power grid | Pins on the planned sides |
| p_l3_dense | lab3_dense.json | Global routing | **Overflow greater than 0** |
| p_l5_cong | lab5_congested.json | full flow | **Route DRC greater than 0, or a long runtime** |
| p_l7_fast | lab7_fast.json (4 ns) | full flow | Post-route setup worse than before routing |

Then it writes `pilot_results.csv` and `pilot_results.json`, plus `fe_lab7_depth.txt` (expected logic depth 15).

## 5. Look at two results by eye (5 minutes)
Inside the container, in `pd/labs/cpu8_pd/configs/` (from `mentor/pd/tools/`, type `cd ../../../pd/labs/cpu8_pd/configs`), one line at a time:
```
librelane --run-tag p_base --flow OpenInKLayout base.json
librelane --run-tag p_l3_dense --flow OpenInOpenROAD lab3_dense.json
```
GUI windows open through WSLg on Windows 11. If no window appears, skip this step and tell us.

## 6. Send back
Send these from `configs/`, for example by dropping them into the project's uploads: **pilot_results.csv, pilot_results.json, pilot_log.txt, fe_lab7_depth.txt**. Also send your laptop's RAM and CPU, and the smoke-test timings. I'll then:
* fill in the expected values in the mentor notes and lab guides
* adjust any config whose effect didn't show (the four bold checks above), then send a second short run if needed
* fix the laptop specification and the disk space figure in the install plan

Also send `mentor/pd/tools/stepwise_doorbell.log` and `mentor/pd/tools/stepwise_cpu8.log`, and copy one file for the CY synthesis lab (free-tool laptops need it). In Ubuntu, outside the container:
```bash
f=$(find ~/.ciel ~/.volare -name sky130_fd_sc_hd__tt_025C_1v80.lib 2>/dev/null | head -1); echo "$f"
cp "$f" ~/Chip-Yathirai/cy/labs/doorbell/03_synthesis_physical_design/
```

## If something fails
* **The smoke test can't pull the image:** check that Docker Desktop is running and that you have internet. On some networks, a proxy blocks the GitHub container registry (ghcr.io and pkg-containers.githubusercontent.com).
* **A job prints `!!! FAILED`:** carry on. Send `pilot_log.txt` along with `configs/runs/<tag>/flow.log`.
* **Out of memory:** Docker Desktop → Settings → Resources. Give WSL at least 6 GB.
