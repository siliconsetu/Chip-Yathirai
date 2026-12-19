# Doorbell testplan (CY verification session)

Design under test: `doorbell_top` (`../01_rtl/`), spec `../docs/spec.md`.
Simulation parameters: DEBOUNCE_BITS 3 (stable 8 clocks), BLINK_BITS 3, IDLE_BITS 6 (64 idle clocks to SLEEP).

A testplan is written **before** the testbench. Each row says what we check, how we check it, which test does it, and which coverage bin proves it happened.

| # | Feature (spec) | Scenario | Pass if | Directed (TB1) | Random (TB2) | File (TB3) | Coverage bin (TB4) |
|---|---|---|---|---|---|---|---|
| 1 | Reset (FR2, FR3) | After reset | display 0, both LEDs off | D1 | | R line | 0 |
| 2 | Count (FR2, FR3) | One clean press | display 1 | D2 | yes | yes | 1 |
| 3 | LED blink (FR4) | Any press | led_blink pulses | D2 | | | 11 |
| 4 | Count (FR2) | Presses 2 to 9 | display follows 2..9 | D3 | yes | yes | 2 to 9 |
| 5 | Wrap, corner case (FR2) | 10th press | display back to 0 | D4 | yes | yes | 10 |
| 6 | Debounce (FR1) | Glitch shorter than 8 clocks | count does not move | D5 | yes | G lines | 15 |
| 7 | Debounce (FR1) | Bouncy press | counts exactly once | D6 | yes | B lines | 16 |
| 8 | One press, one count (FR1) | Hold 30+ clocks | counts exactly once | D7 | | P 40 | 17 |
| 9 | Sleep (FR5, FR7) | Short idle | sleep_led stays 0 | D8 | yes | yes | |
| 10 | Sleep (FR5, FR7) | Idle 64+ clocks | sleep_led goes 1 | D8 | yes | I 80 | 12 |
| 11 | Wake (FR6) | Press while asleep | sleep_led 0 and count +1 | D9 | yes | yes | 13 |
| 12 | Reset (FR2) | Reset in the middle of counting | display 0 | D10 | | R line | 14 |

**Out of scope here:** production parameter values (16/20/24 bits), the low-power top (`doorbell_top_lowpower`), timing and gate-level simulation.

## Testbenches (run in this order)

| TB | File | Type | What is new |
|---|---|---|---|
| 1 | `tb1_directed.v` | Directed | Hand-written tests D1 to D10, one per testplan row |
| 2 | `tb2_random.v` | Random | Seeded random presses, bounces, glitches and gaps; a reference model predicts the display |
| 3 | `tb3_file_input.v` | File input | Stimulus and expected answers read from `stimulus.txt` |
| 4 | `tb4_all.v` | All-in-one | Directed + random + file input, **file output** (`results.csv`, `coverage.txt`) and **functional coverage** (18 bins) |

All four use the same frame, `tb_doorbell_common.vh` (DUT, clock, stimulus tasks, reference model, checker, summary), and the test sequences live in `test_directed.vh`, `test_random.vh` and `test_file_input.vh`, so TB4 reuses them unchanged.
