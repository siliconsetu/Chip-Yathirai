// =============================================================
// Chip Yathirai - tb_sleep_fsm_2p
// RTL coding session: self-checking testbench for sleep_fsm_2p
//
// HOW TO RUN (from this folder):
//   iverilog -o tb_2p.vvp tb_sleep_fsm_2p.v sleep_fsm_2p.v ../01_rtl/sleep_fsm.v
//   vvp tb_2p.vvp
//
// Checks:
//   1. Directed: AWAKE after reset, SLEEP after 2^IDLE_BITS idle
//      cycles, AWAKE again after one press.
//   2. Corner case: a press on the exact timeout cycle keeps it AWAKE.
//   3. Equivalence: the two-part FSM and the one-block FSM from
//      01_rtl/sleep_fsm.v get the same random presses and must
//      give the same sleep_out on every clock edge.
// =============================================================

`timescale 1ns/1ps

module tb_sleep_fsm_2p;

    reg  clk, rst_n, activity;
    wire sleep_2p, sleep_1b;
    integer errors = 0;
    integer i;

    // Small IDLE_BITS so the timeout comes after 16 cycles
    sleep_fsm_2p #(.IDLE_BITS(4)) dut (
        .clk(clk), .rst_n(rst_n), .activity(activity), .sleep_out(sleep_2p));

    sleep_fsm    #(.IDLE_BITS(4)) ref_1b (
        .clk(clk), .rst_n(rst_n), .activity(activity), .sleep_out(sleep_1b));

    always #5 clk = ~clk;

    // Compare the two designs on every falling edge (outputs settled)
    always @(negedge clk) if (rst_n && (sleep_2p !== sleep_1b)) begin
        $display("[EQUIV] FAIL at %0t: two-part=%b one-block=%b", $time, sleep_2p, sleep_1b);
        errors = errors + 1;
    end

    initial begin
        $dumpfile("tb_sleep_fsm_2p.vcd");
        $dumpvars(0, tb_sleep_fsm_2p);

        clk = 0; rst_n = 0; activity = 0;
        #12 rst_n = 1;

        @(posedge clk); #1;
        if (sleep_2p !== 1'b0) begin $display("[TEST 1] FAIL: not AWAKE after reset"); errors = errors + 1; end
        else                         $display("[TEST 1] PASS: AWAKE after reset");

        repeat (20) @(posedge clk); #1;
        if (sleep_2p !== 1'b1) begin $display("[TEST 2] FAIL: no SLEEP after idle timeout"); errors = errors + 1; end
        else                         $display("[TEST 2] PASS: SLEEP after idle timeout");

        activity = 1; @(posedge clk); #1 activity = 0;
        if (sleep_2p !== 1'b0) begin $display("[TEST 3] FAIL: press did not wake the FSM"); errors = errors + 1; end
        else                         $display("[TEST 3] PASS: one press wakes the FSM");

        // Corner case: a press on the very cycle the timer runs out.
        // The press must win: the FSM stays AWAKE.
        wait (dut.idle_done === 1'b1); #1 activity = 1;
        @(posedge clk); #1 activity = 0;
        if (sleep_2p !== 1'b0) begin $display("[TEST 4] FAIL: press on the timeout cycle still slept"); errors = errors + 1; end
        else                         $display("[TEST 4] PASS: press on the timeout cycle keeps it AWAKE");

        // Random presses: sparse, so both long idle and quick presses occur
        for (i = 0; i < 2000; i = i + 1) begin
            @(posedge clk); #1 activity = (($random & 31) == 0);
        end
        activity = 0; repeat (3) @(posedge clk);
        if (errors == 0) $display("[TEST 5] PASS: two-part == one-block for 2000 random cycles");

        if (errors == 0) $display("\n*** ALL TESTS PASSED ***");
        else             $display("\n*** %0d TEST(S) FAILED ***", errors);
        $finish;
    end

endmodule
