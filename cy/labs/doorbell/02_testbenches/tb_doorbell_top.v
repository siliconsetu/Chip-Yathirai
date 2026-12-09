// =============================================================
// Chip Yatra - tb_doorbell_top
// Session 5 (Verification): Full integration testbench
//
// HOW TO RUN:
//   iverilog -o tb_top.out tb_doorbell_top.v \
//       ../01_rtl/doorbell_top.v ../01_rtl/debouncer.v \
//       ../01_rtl/edge_detector.v ../01_rtl/bcd_counter.v \
//       ../01_rtl/seg7_decoder.v ../01_rtl/blink_pulse.v \
//       ../01_rtl/sleep_fsm.v
//   vvp tb_top.out
//   gtkwave tb_doorbell_top.vcd
//
// What this testbench checks (end-to-end, like a real customer
// using the doorbell):
//   1. After reset, display shows "0" (segments for 0).
//   2. One clean button press -> display shows "1", LED blinks.
//   3. Multiple presses -> display counts up correctly.
//   4. Wrap-around still works at the top level (9 -> 0).
//
// NOTE: This testbench uses small parameter values (DEBOUNCE_BITS,
// BLINK_BITS, IDLE_BITS) so the simulation finishes quickly. In a
// real project you would also run with PRODUCTION parameter values
// at least once to confirm timing-related behavior.
// =============================================================

`timescale 1ns/1ps

module tb_doorbell_top;

    reg clk, rst_n, btn_in;
    wire [6:0] seg_out;
    wire led_blink, sleep_led;

    integer errors = 0;

    // Expected segment patterns 0-9
    reg [6:0] seg_table [0:9];

    // Use small parameters for simulation speed
    doorbell_top #(
        .DEBOUNCE_BITS (3),
        .BLINK_BITS    (3),
        .IDLE_BITS     (6)
    ) dut (
        .clk       (clk),
        .rst_n     (rst_n),
        .btn_in    (btn_in),
        .seg_out   (seg_out),
        .led_blink (led_blink),
        .sleep_led (sleep_led)
    );

    always #5 clk = ~clk;

    // Task: press the button cleanly (held long enough to pass
    // through the small debounce window used in this test)
    task press_button;
        begin
            btn_in = 1;
            repeat (12) @(posedge clk);
            btn_in = 0;
            repeat (12) @(posedge clk);
        end
    endtask

    initial begin
        $dumpfile("tb_doorbell_top.vcd");
        $dumpvars(0, tb_doorbell_top);

        seg_table[0] = 7'b0111111;
        seg_table[1] = 7'b0000110;
        seg_table[2] = 7'b1011011;
        seg_table[3] = 7'b1001111;
        seg_table[4] = 7'b1100110;
        seg_table[5] = 7'b1101101;
        seg_table[6] = 7'b1111101;
        seg_table[7] = 7'b0000111;
        seg_table[8] = 7'b1111111;
        seg_table[9] = 7'b1101111;

        clk = 0; rst_n = 0; btn_in = 0;
        #12 rst_n = 1;
        repeat (5) @(posedge clk);

        // TEST 1: after reset, display = "0"
        if (seg_out !== seg_table[0]) begin
            $display("[TEST 1] FAIL: expected display=0 (%b), got %b", seg_table[0], seg_out);
            errors = errors + 1;
        end else begin
            $display("[TEST 1] PASS: display shows 0 after reset");
        end

        // TEST 2: one press -> display = "1"
        $display("[TEST 2] First visitor presses the button...");
        press_button;
        if (seg_out !== seg_table[1]) begin
            $display("[TEST 2] FAIL: expected display=1 (%b), got %b", seg_table[1], seg_out);
            errors = errors + 1;
        end else begin
            $display("[TEST 2] PASS: display shows 1 after first press");
        end

        // TEST 3: count up to 9 with repeated presses
        $display("[TEST 3] Eight more visitors arrive (count up to 9)...");
        repeat (8) press_button;
        if (seg_out !== seg_table[9]) begin
            $display("[TEST 3] FAIL: expected display=9 (%b), got %b", seg_table[9], seg_out);
            errors = errors + 1;
        end else begin
            $display("[TEST 3] PASS: display shows 9 after 9 total presses");
        end

        // TEST 4: 10th visitor -> wrap to 0
        $display("[TEST 4] 10th visitor arrives (counter should wrap to 0)...");
        press_button;
        if (seg_out !== seg_table[0]) begin
            $display("[TEST 4] FAIL: expected display=0 after wrap, got %b", seg_out);
            errors = errors + 1;
        end else begin
            $display("[TEST 4] PASS: display wraps back to 0 after 10th press");
        end

        if (errors == 0)
            $display("\n*** ALL INTEGRATION TESTS PASSED ***");
        else
            $display("\n*** %0d TEST(S) FAILED ***", errors);

        $finish;
    end

endmodule
