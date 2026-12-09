// =============================================================
// Chip Yatra - tb_bcd_counter
// Session 5 (Verification): Self-checking testbench #3
//
// HOW TO RUN:
//   iverilog -o tb_bcd.out tb_bcd_counter.v ../01_rtl/bcd_counter.v
//   vvp tb_bcd.out
//
// What this testbench checks:
//   1. Counter starts at 0 after reset.
//   2. Counter increments by 1 on each 'inc' pulse.
//   3. Counter WRAPS from 9 back to 0 (this is the kind of
//      "corner case" / boundary condition that verification
//      engineers specifically hunt for).
// =============================================================

`timescale 1ns/1ps

module tb_bcd_counter;

    reg clk, rst_n, inc;
    wire [3:0] count;

    integer errors = 0;
    integer i;

    bcd_counter dut (
        .clk    (clk),
        .rst_n  (rst_n),
        .inc    (inc),
        .count  (count)
    );

    always #5 clk = ~clk;

    task check_count(input [3:0] expected, input [127:0] msg);
        begin
            if (count !== expected) begin
                $display("  FAIL (%0s): expected count=%0d, got %0d", msg, expected, count);
                errors = errors + 1;
            end else begin
                $display("  PASS (%0s): count=%0d", msg, count);
            end
        end
    endtask

    initial begin
        $dumpfile("tb_bcd_counter.vcd");
        $dumpvars(0, tb_bcd_counter);

        clk = 0; rst_n = 0; inc = 0;
        #12 rst_n = 1;
        @(posedge clk);

        // TEST 1: reset value
        check_count(4'd0, "reset value");

        // TEST 2: count up to 9
        $display("[TEST 2] Incrementing 0 -> 9...");
        for (i = 1; i <= 9; i = i + 1) begin
            inc = 1; @(posedge clk); inc = 0; @(posedge clk);
            check_count(i, "incrementing");
        end

        // TEST 3: wrap-around (this is the critical corner case!)
        $display("[TEST 3] Wrap-around 9 -> 0...");
        inc = 1; @(posedge clk); inc = 0; @(posedge clk);
        check_count(4'd0, "wrap-around");

        // TEST 4: no increment when inc=0
        $display("[TEST 4] inc=0 should hold value...");
        repeat (3) @(posedge clk);
        check_count(4'd0, "holding value with inc=0");

        if (errors == 0)
            $display("\n*** ALL TESTS PASSED ***");
        else
            $display("\n*** %0d TEST(S) FAILED ***", errors);

        $finish;
    end

endmodule
