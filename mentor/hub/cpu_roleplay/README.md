# CPU role-play on the hub (FE-RP1, hub version): standalone bundle (hub3: with demo stepping)

Two teams of 7 play one 8-bit CPU each and run the Fibonacci program by passing values on their phones.
Not part of the repo yet: if it works in the hall it can become a hub module or a separate hub2.

## Run (any laptop with Python 3.8+, no installs)
    python3 cpu_roleplay.py --port 8090 --pin 4321
* Players: `http://<laptop-ip>:8090/`. Type a name, pick team and role. Others can type a predicted output.
* Board (projector): `http://<laptop-ip>:8090/board`. Both CPUs side by side: current instruction, PC AR CR A B C D,
  the three buses, memory 0-19 and 100-102 (last cell read or written is highlighted), output, mistakes, event log.
* Host: `http://<laptop-ip>:8090/host` (PIN). Team names, iterations (memory 100), reset, strict mode, auto buses,
  free a role, audience predictions, expected output.
Works over the hall wifi or the laptop hotspot, like the main hub (different port, so both can run together).

## Demo stepping (new in hub3)
On `/host`, under "Demo stepping", each team has three buttons. The server plays every role correctly:
* **Next hand-off**: one move (a Control Unit command, or one role's answer). The board shows "Waiting for ..." with the exact request.
* **Next instruction**: runs until the current instruction is complete (e.g. LOAD (100) -> D), then stops.
* **Run to end**: finishes the program.
Start from a fresh CPU (Reset). Use it to explain fetch-decode-execute before the students play, or to finish a round that runs out of time.
The board now also shows, for each team, who the CPU is waiting for.

## The 7 roles
| Role | Their page shows | They do |
|---|---|---|
| Control Unit | Command Register, operand, byte from the Data Bus, decoded command, command buttons, command table | Runs fetch, decode, execute with the buttons |
| ALU + Registers | A B C D | Types new register values, puts a register on the Data Bus, ADD, DEC, answers "is D zero?" |
| PC + Address Register | PC, AR | Types PC+1, jump target, new AR; sends PC or AR to the Address Bus |
| Memory | All memory cells | On a read: looks up the cell and types the byte. On a write: types the value into the cell |
| Address Bus | the request | Types the address it carries to Memory |
| Data Bus | the request | Types the value it carries (CU <-> Memory, ALU -> Memory) |
| Control Bus | the request | Delivers "read" or "write" to Memory |

Memory acts only when the address AND the command have arrived (and the data, for a write), as on the role card.
Every value a student types is checked against what it should be:
* **Strict** (default): a wrong value is rejected with "Not quite. Check again." and counted as a mistake.
* **Free**: wrong values are accepted and travel on (the board marks them red): good for showing how one bad bit breaks a program.
* **Auto buses**: the three buses forward by themselves. About half the hand-offs; use it if time is short.

## Timing (hand-offs at roughly 4 to 6 seconds each)
| Iterations (mem 100) | Output | Instructions | Hand-offs (manual buses) | Approx. time |
|---|---|---|---|---|
| 1 | 2 | 11 | 165 (87 with auto buses) | 12 to 15 min (6 to 8) |
| 3 (role card) | 5 | 27 | 411 | 30 to 40 min |
| 12 | 121 (8-bit overflow) | 99 | about 1,500 | too long live: show with the bot |
For a 20-minute slot: iterations 1 with manual buses, or 3 with auto buses.

## Rehearsal / test (server first, then the bot in a second terminal)
    python3 cpu_roleplay.py --port 8090 &
    python3 test_bot.py --port 8090 --team t1 --iters 3     # plays all 7 roles, checks output 5
The bot is also a worked script of the exact button sequence for the Control Unit (see the loop at the end of test_bot.py).
Tested here: iterations 1, 3 and 12, manual and auto buses, strict and free mode, PASS.

## Files
* `cpu_roleplay.py`: server (Python standard library only). State is kept in memory and mirrored to `roleplay_state.json`.
* `static/index.html`: player, board and host pages.
* `test_bot.py`: plays a full run through the API.
