# Chip Yathirai unit, Crucible style: `igny run make` or `make <stage>`.
SHELL := /bin/bash
.PHONY: all flow lint sim verify uvm synth clean
all: sim
flow lint sim verify uvm synth:
	bash run_flow.sh $@
clean:
	rm -rf 00_lint/*.txt 02_sim/*.out 02_sim/*.log 03_verification/obj_* 03_verification/*.log 04_synthesis/*.log 04_synthesis/synth_output.v
