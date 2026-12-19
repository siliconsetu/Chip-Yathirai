# CY verification session: four testbenches for the doorbell (80 min)

Plain Verilog with Icarus Verilog. Same pairs as Lab 1 and Lab 2. Deck: `cy/decks/Anchor_CY_Verification_Doorbell_Student.pptx`.

**Goal:** verify the whole doorbell (`doorbell_top`) against its testplan with four testbenches, run one after another. Each one adds one idea: directed, random, file input, then file output and coverage.

**Files:** `cy/labs/doorbell/verif_session/` (start with `testplan.md`). Run in Crucible from `crucible/chipyatra_doorbell` with `igny run make verif`, or without Crucible: `sh run_verif.sh <step>` in `verif_session/`.

## Steps
1. **Testplan (10 min).** Read `testplan.md` with your partner. For each row, say which spec line (FR1 to FR7) it proves.
2. **TB1 directed (10 min).** Open `test_directed.vh`, run `sh run_verif.sh 1`: 15 checks pass. Open `tb1_directed.vcd` in GTKWave and find D4 (the wrap) and D8 (sleep).
3. **TB2 random (10 min).** Run `sh run_verif.sh 2`, then `sh run_verif.sh 2 +seed=7 +n=500`. Who decides the expected answer now? (Answer: the reference model `exp_count`.)
4. **TB3 file input (10 min).** Run `sh run_verif.sh 3`. Add two lines to `stimulus.txt` (one press, one glitch) with the expected digits, and run again. Put a wrong expected digit on purpose: does it FAIL?
5. **TB4 all, file output and coverage (15 min).** Run `sh run_verif.sh 4`. Open `results.csv` and `coverage.txt`. Then run `sh run_verif.sh 4 +no_directed +no_file +n=10`: which bins are holes, and which directed test fills each one?
6. **Bug hunt (5 min).** Run `sh run_verif.sh bug`. Which check fails first, and what is the bug?

## Exit check
`sh run_verif.sh` ends with `Verification session: 5/5 passed`, and you can name one hole that random testing alone missed. Stop on time.
