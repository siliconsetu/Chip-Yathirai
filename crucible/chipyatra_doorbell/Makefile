# Chip Yathirai unit, Crucible style: `igny run make` or `make <stage>`.
SHELL := /bin/bash
.PHONY: all flow lint sim verify uvm synth lab1 lab2 verif clean
all: sim
flow lint sim verify uvm synth lab1 lab2 verif:
	bash run_flow.sh $@
clean:
	rm -rf 00_lint/*.txt 02_sim/*.out 02_sim/*.log 03_verification/obj_* 03_verification/*.log 03_verification/*.out 03_verification/*.vcd 03_verification/results.csv 03_verification/coverage.txt 04_synthesis/*.log 04_synthesis/synth_output.v 02_sim/lab1 02_sim/lab2
