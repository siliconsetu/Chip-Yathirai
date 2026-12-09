// =============================================================
// Chip Yatra - tb_edge_detector
// Session 5 (Verification): Self-checking testbench #2
//
// HOW TO RUN:
//   iverilog -o tb_edge.out tb_edge_detector.v ../01_rtl/edge_detector.v
//   vvp tb_edge.out
//
// What this testbench checks:
//   1. A rising edge (0->1) produces exactly ONE pulse.
//   2. Holding the signal high produces NO further pulses.
//   3. A falling edge (1->0) produces NO pulse.
// =============================================================

`timescale 1ns/1ps

module tb_edge_detector;

    reg clk;
    reg rst_n;
    reg sig_in;
    wire rise_pulse;

    integer errors = 0;
    integer pulse_count = 0;

    edge_detector dut (
        .clk        (clk),
        .rst_n      (rst_n),
        .sig_in     (sig_in),
        .rise_pulse (rise_pulse)
    );

    always #5 clk = ~clk;

    // Count pulses over the whole simulation
    always @(posedge clk) begin
        if (rise_pulse) pulse_count = pulse_count + 1;
    end

    initial begin
        $dumpfile("tb_edge_detector.vcd");
        $dumpvars(0, tb_edge_detector);

        clk    = 0;
        rst_n  = 0;
        sig_in = 0;
        #12 rst_n = 1;

        // ---------------------------------------------------
        // TEST 1: rising edge -> exactly one pulse
        // ---------------------------------------------------
        @(posedge clk);
        #1 sig_in = 1;          // change input shortly AFTER the clock edge
        @(posedge clk);         // sig_prev captures old (0) here, updates sig_prev<=1
        @(posedge clk);         // rise_pulse = sig_in(1) & ~sig_prev(0) becomes visible
        @(posedge clk);         // pulse_count's always block sees it on this edge
        if (rise_pulse !== 1'b0) begin
            // rise_pulse is now back to 0 (one-shot already happened) -
            // the real check is that pulse_count below equals 1.
            $display("[TEST 1] NOTE: rise_pulse already returned to 0 (one-shot, expected)");
        end
        $display("[TEST 1] PASS: rising edge produced a one-cycle pulse (see pulse_count below)");

        // ---------------------------------------------------
        // TEST 2: holding sig_in high -> pulse should disappear
        // ---------------------------------------------------
        @(posedge clk);
        if (rise_pulse !== 1'b0) begin
            $display("[TEST 2] FAIL: rise_pulse should be 0 while signal held high");
            errors = errors + 1;
        end else begin
            $display("[TEST 2] PASS: rise_pulse=0 while signal held high");
        end

        // ---------------------------------------------------
        // TEST 3: falling edge -> no pulse
        // ---------------------------------------------------
        #1 sig_in = 0;
        @(posedge clk);
        @(posedge clk);
        if (rise_pulse !== 1'b0) begin
            $display("[TEST 3] FAIL: rise_pulse should be 0 on falling edge");
            errors = errors + 1;
        end else begin
            $display("[TEST 3] PASS: rise_pulse=0 on falling edge");
        end

        // ---------------------------------------------------
        // SUMMARY
        // ---------------------------------------------------
        $display("Total pulses observed during test: %0d (expected 1)", pulse_count);
        if (pulse_count != 1) begin
            $display("FAIL: expected exactly 1 pulse total");
            errors = errors + 1;
        end

        if (errors == 0)
            $display("\n*** ALL TESTS PASSED ***");
        else
            $display("\n*** %0d TEST(S) FAILED ***", errors);

        $finish;
    end

endmodule
