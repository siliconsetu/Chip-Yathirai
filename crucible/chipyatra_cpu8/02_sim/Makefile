# Same entry point as the Crucible UART starter: cd 02_sim && igny run make
SHELL := /bin/bash
PROJECT_ROOT := $(abspath ..)
.PHONY: all sim clean
all: sim
sim:
	cd "$(PROJECT_ROOT)" && bash run_flow.sh sim
clean:
	rm -f *.out *.log
