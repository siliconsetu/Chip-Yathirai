# Chip Yathirai on Crucible (pilot)

Two Crucible units, laid out like `hw/protocols/uart` in igNYTION-IO/crucible-asic-starter:

| Unit | Used in | Stages |
|---|---|---|
| `chipyatra_doorbell` | Days 1-2 (Hall-CY demos) | lint, sim (7 benches), synth |
| `chipyatra_cpu8` | FE track labs (Days 2-4) | lint, sim (+negative control), verify (Lab 8), uvm, synth |

Sources are not copied: the units read `cy/labs/doorbell` and `fe/labs/cpu8` from this repo, so keep the repo whole.

## Pilot steps (WSL, after the Crucible install guide)

```bash
sudo apt install -y g++ z3          # z3 is needed for randomize() in Lab 8
git clone https://github.com/siliconsetu/Chip-Yathirai   # or: git pull --ff-only
igny init
unset CRUCIBLE_ENV
igny cache sync

# Doorbell (CY demos)
cd Chip-Yathirai/crucible/chipyatra_doorbell
igny workspace sync
cd 02_sim && igny run make           # expect: Doorbell simulation: 7/7 testbenches passed
cd .. && igny run make lint
igny run make synth                  # IHP SG13G2 cells if the PDK is cached, else generic gates
igny run make lab1                   # CY Lab 1: lints and simulates cy/labs/doorbell/lab1_starter (LAB1_DECODER=1 adds the decoder)
igny run make lab2                   # CY Lab 2: the student's testbench must pass their counter and fail the buggy one

# CPU8 (FE labs)
cd ../chipyatra_cpu8
igny workspace sync
cd 02_sim && igny run make           # expect: ALL TESTS PASSED and "negative control"
cd .. && igny run make lint
igny run make verify                 # Lab 8 class-based testbench (Verilator --binary --timing)
igny run make synth
igny run make flow                   # lint + sim + verify + synth in one go
```

Each stage ends with a `PASS ...` line; any failure stops with a non-zero exit.

## If something fails

* **`igny workspace sync` rejects the "chipyatra" environment**: edit `crucible.toml` in that unit and set `environment = "janestreet-uart"` and `environments = ["janestreet-uart"]`. The tool versions are identical.
* **No Crucible at all**: `NO_IGNY=1 make flow` runs the same stages with tools on PATH.
* **`make uvm`** needs Verilator 5.052 (the UVM 2020-3.2 bench). Crucible pins Verilator 5.047, so run UVM with the 5.052 build outside igny: `NO_IGNY=1 make uvm`.

## Notes for the pilot

* Crucible's lock pins iverilog 14.0, Verilator 5.047, Yosys 0.63. The FE decks quote 5.052 for UVM only. Lab 8 (constraints, needs z3) was verified on 5.052; please confirm it on 5.047 during the pilot.
* Crucible's physical flow targets **IHP SG13G2**. The PD stream stays on Sky130 with LibreLane, so these units stop at synthesis.
* Verified here (Verilator 5.052, Yosys 0.33, Icarus 12, IHP SG13G2 typ liberty): CPU8 flow PASS (336 cells, 6372 um2), doorbell flow PASS (7/7, 6061 um2).
