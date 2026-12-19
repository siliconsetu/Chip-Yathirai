# Sleep FSM pitfall hunt: answer key (mentor only)

File: `sleep_fsm_buggy.v`. Five mistakes. Give one hint per team at a time.

| # | Where | Mistake | What it builds or breaks | Fix |
|---|-------|---------|--------------------------|-----|
| 1 | Part 1 | `state = next_state;` blocking in a clocked block | Works here by luck; with more than one clocked signal, order of statements changes the result and sim can differ from gates | `state <= next_state;` |
| 2 | Part 1 | No reset on `state` (`always @(posedge clk)` only) | `state` starts as X in simulation, unknown on silicon; sleep_out is X until the first transition | Add `or negedge rst_n` and `if (!rst_n) state <= AWAKE;` |
| 3 | Part 2 | Sensitivity list `@(state or activity)` misses `idle_done` | Simulation does not wake the block when the timer runs out; synthesis ignores the list, so gates and sim disagree | `always @(*)` |
| 4 | Part 2 | No default assignment: `next_state` not assigned when the `if` is false | Latch on `next_state` (yosys: "Latch inferred for signal next_state") | First line `next_state = state;` |
| 5 | Part 2 | Magic numbers `1'b0`/`1'b1` and no `default:` branch | Hard to read, easy to mistype, no safe recovery if encoding grows | `localparam AWAKE/SLEEP`, add `default: next_state = AWAKE;` |

Bonus (spot it, no fix needed here): the idle counter keeps its value while asleep only because `idle_done` stops it. The reference file says it outright with `state == AWAKE`.

Quick checks students can run:
- `yosys -p "read_verilog sleep_fsm_buggy.v; proc; opt" | grep "^Latch inferred"` shows mistake 4.
- Swap the module name into `tb_sleep_fsm_2p.v` (`sleep_fsm_2p #` to `sleep_fsm_buggy #`): every test fails because of mistake 2 (X state).
