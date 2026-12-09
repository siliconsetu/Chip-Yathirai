# cpu8_core constraints (PD Lab 1). Period comes from the config (CLOCK_PERIOD).
set clk_period $::env(CLOCK_PERIOD)
create_clock -name clk -period $clk_period [get_ports clk]
set_clock_uncertainty 0.25 [get_clocks clk]
set_clock_transition 0.15 [get_clocks clk]

# Memory and status pins: assume the outside world uses 30% of the period.
set io_delay [expr {0.30 * $clk_period}]
set_input_delay  $io_delay -clock clk [get_ports {mem_rdata[*]}]
set_output_delay $io_delay -clock clk [get_ports {mem_addr[*] mem_we mem_wdata[*] out_data[*] out_valid halted illegal carry}]

# Reset is asynchronous: do not time it as a data path.
set_false_path -from [get_ports rst_n]

set_load 0.02 [all_outputs]
set_driving_cell -lib_cell sky130_fd_sc_hd__buf_2 [all_inputs]
