# Doorbell verification session (CY)

Plain Verilog (Icarus Verilog), four testbenches used one after another on the doorbell `doorbell_top`.

| Step | Run | Expect |
|---|---|---|
| TB1 directed | `sh run_verif.sh 1` | `ALL 15 CHECKS PASSED` |
| TB2 random | `sh run_verif.sh 2` (try `+seed=7 +n=500`) | `ALL ... CHECKS PASSED` |
| TB3 file input | `sh run_verif.sh 3` (edit `stimulus.txt`) | `ALL 31 CHECKS PASSED` |
| TB4 all + file output + coverage | `sh run_verif.sh 4` | `18/18 bins (100%)`, `results.csv`, `coverage.txt` |
| Coverage holes | `sh run_verif.sh 4 +no_directed +no_file +n=10` | 4 holes (digit 9, wrap, reset mid-count, long press) |
| Bug hunt | `sh run_verif.sh bug` | FAIL: TB4 catches the counter that wraps at 10 |
| Everything | `sh run_verif.sh` | `Verification session: 5/5 passed` |

In Crucible: from `crucible/chipyatra_doorbell`, `igny run make verif`.

Files: `testplan.md` (start here), `tb_doorbell_common.vh` (the common frame), `test_*.vh` (test sequences), `tb1..tb4` (the testbenches), `stimulus.txt` (file input). Waveforms: `gtkwave tb1_directed.vcd` (and the others).
