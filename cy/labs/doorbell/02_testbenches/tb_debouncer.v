// =============================================================
// Chip Yatra - tb_debouncer
// Session 5 (Verification): Self-checking testbench #1
//
// HOW TO RUN (on EDA Cloud or any Icarus Verilog setup):
//   iverilog -o tb_debouncer.out tb_debouncer.v ../01_rtl/debouncer.v
//   vvp tb_debouncer.out
//   gtkwave tb_debouncer.vcd      (optional - view waveforms)
//
// What this testbench checks:
//   1. A clean, stable button press IS registered.
//   2. A noisy/bouncing input is FILTERED OUT (does not toggle
//      btn_out rapidly).
//   3. After the bounce settles, btn_out follows the stable value.
// =============================================================

`timescale 1ns/1ps

module tb_debouncer;

    reg clk;
    reg rst_n;
    reg btn_in;
    wire btn_out;

    integer errors = 0;

    // Use a SMALL debounce window for simulation speed
    debouncer #(.CNT_WIDTH(4)) dut (
        .clk     (clk),
        .rst_n   (rst_n),
        .btn_in  (btn_in),
        .btn_out (btn_out)
    );

    // 10 ns clock period
    always #5 clk = ~clk;

    initial begin
        $dumpfile("tb_debouncer.vcd");
        $dumpvars(0, tb_debouncer);

        clk    = 0;
        rst_n  = 0;
        btn_in = 0;
        #12 rst_n = 1;

        // ---------------------------------------------------
        // TEST 1: stable press should eventually register
        // ---------------------------------------------------
        $display("[TEST 1] Applying a stable button press...");
        btn_in = 1;
        repeat (40) @(posedge clk);  // wait long enough to debounce
        if (btn_out !== 1'b1) begin
            $display("  FAIL: btn_out expected 1, got %b", btn_out);
            errors = errors + 1;
        end else begin
            $display("  PASS: btn_out = 1 after stable press");
        end

        // ---------------------------------------------------
        // TEST 2: simulate a "bouncy" release - toggling input
        // quickly should NOT immediately flip btn_out
        // ---------------------------------------------------
        $display("[TEST 2] Simulating contact bounce on release...");
        btn_in = 0; @(posedge clk);
        btn_in = 1; @(posedge clk);
        btn_in = 0; @(posedge clk);
        btn_in = 1; @(posedge clk);
        btn_in = 0; @(posedge clk);
        // At this point, very few cycles have passed - btn_out
        // should still read 1 (old stable value), proving the
        // bounce was filtered.
        if (btn_out !== 1'b1) begin
            $display("  FAIL: btn_out changed too early during bounce (got %b)", btn_out);
            errors = errors + 1;
        end else begin
            $display("  PASS: btn_out held steady during bounce");
        end

        // ---------------------------------------------------
        // TEST 3: after bounce settles to 0, btn_out should
        // follow within the debounce window
        // ---------------------------------------------------
        $display("[TEST 3] Letting input settle low...");
        btn_in = 0;
        repeat (40) @(posedge clk);
        if (btn_out !== 1'b0) begin
            $display("  FAIL: btn_out expected 0 after settling, got %b", btn_out);
            errors = errors + 1;
        end else begin
            $display("  PASS: btn_out = 0 after settling");
        end

        // ---------------------------------------------------
        // SUMMARY
        // ---------------------------------------------------
        if (errors == 0)
            $display("\n*** ALL TESTS PASSED ***");
        else
            $display("\n*** %0d TEST(S) FAILED ***", errors);

        $finish;
    end

endmodule
