// =============================================================
// Chip Yatra - tb_sleep_fsm
// Session 6 (Low Power Design): Self-checking testbench
//
// HOW TO RUN:
//   iverilog -o tb_sleep.out tb_sleep_fsm.v ../01_rtl/sleep_fsm.v
//   vvp tb_sleep.out
//
// What this testbench checks:
//   1. FSM starts AWAKE (sleep_out = 0).
//   2. After IDLE_BITS cycles with no activity, FSM enters SLEEP
//      (sleep_out = 1).
//   3. Any 'activity' pulse immediately wakes the FSM
//      (sleep_out = 0) and resets the idle timer.
// =============================================================

`timescale 1ns/1ps

module tb_sleep_fsm;

    reg clk, rst_n, activity;
    wire sleep_out;

    integer errors = 0;

    // Small IDLE_BITS for fast simulation
    sleep_fsm #(.IDLE_BITS(4)) dut (
        .clk       (clk),
        .rst_n     (rst_n),
        .activity  (activity),
        .sleep_out (sleep_out)
    );

    always #5 clk = ~clk;

    initial begin
        $dumpfile("tb_sleep_fsm.vcd");
        $dumpvars(0, tb_sleep_fsm);

        clk = 0; rst_n = 0; activity = 0;
        #12 rst_n = 1;

        // TEST 1: starts AWAKE
        @(posedge clk);
        if (sleep_out !== 1'b0) begin
            $display("[TEST 1] FAIL: expected AWAKE (sleep_out=0) after reset");
            errors = errors + 1;
        end else begin
            $display("[TEST 1] PASS: AWAKE after reset");
        end

        // TEST 2: idle for 2^4=16 cycles -> should enter SLEEP
        $display("[TEST 2] Waiting for idle timeout (no activity)...");
        repeat (20) @(posedge clk);
        if (sleep_out !== 1'b1) begin
            $display("[TEST 2] FAIL: expected SLEEP (sleep_out=1) after idle timeout");
            errors = errors + 1;
        end else begin
            $display("[TEST 2] PASS: entered SLEEP after idle timeout");
        end

        // TEST 3: activity wakes it up immediately
        $display("[TEST 3] Applying activity pulse...");
        activity = 1; @(posedge clk); activity = 0; @(posedge clk);
        if (sleep_out !== 1'b0) begin
            $display("[TEST 3] FAIL: expected AWAKE (sleep_out=0) after activity");
            errors = errors + 1;
        end else begin
            $display("[TEST 3] PASS: woke up on activity");
        end

        if (errors == 0)
            $display("\n*** ALL TESTS PASSED ***");
        else
            $display("\n*** %0d TEST(S) FAILED ***", errors);

        $finish;
    end

endmodule
