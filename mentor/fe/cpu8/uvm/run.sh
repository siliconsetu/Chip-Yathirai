#!/bin/sh
# MENTOR: build and run the reference CPU8 UVM bench with Verilator 5.052 (needs z3 on PATH).
# Uses the student-side support files in fe/labs/cpu8 (tb/common, tb/uvm, rtl) and the reference
# cpu8_uvm_pkg.sv in this folder. The first build compiles UVM (a few minutes). Later runs reuse obj_dir.
set -e
cd "$(dirname "$0")"
C=../../../../fe/labs/cpu8
U=$C/tb/uvm/uvm-2020.3.2
if [ ! -x obj_dir/Vtb_top ] || [ "$1" = "rebuild" ]; then
  verilator --binary --timing --vpi -j 0 -Wno-fatal -Wno-lint -Wno-style --coverage-user \
    -CFLAGS -O0 +incdir+$U $U/uvm_pkg_all_v2020_3_2_dpi.svh \
    $C/tb/common/cpu8_pkg.sv $C/tb/uvm/cpu8_if.sv cpu8_uvm_pkg.sv $C/tb/uvm/tb_top.sv $C/rtl/*.v \
    $U/dpi/uvm_dpi.cc --top-module tb_top
fi
./obj_dir/Vtb_top +UVM_NO_RELNOTES +COUNT=${COUNT:-50} +ntb_random_seed=${SEED:-1} | tee sim.log
verilator_coverage --annotate-min 1 coverage.dat | grep -E "covergroup" || true
