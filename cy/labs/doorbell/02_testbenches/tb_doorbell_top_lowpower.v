// =============================================================
// Chip Yatra - tb_doorbell_top_lowpower
// Session 6 (Low Power Design): Self-checking testbench
//
// HOW TO RUN:
//   iverilog -o tb_lp.out tb_doorbell_top_lowpower.v \
//       ../01_rtl/doorbell_top_lowpower.v ../01_rtl/debouncer.v \
//       ../01_rtl/edge_detector.v ../01_rtl/bcd_counter.v \
//       ../01_rtl/seg7_decoder.v ../01_rtl/blink_pulse.v \
//       ../01_rtl/sleep_fsm.v
//   vvp tb_lp.out
//
// What this testbench checks:
//   1. Functionally identical behavior to doorbell_top while
//      AWAKE (counter still increments correctly).
//   2. After idle timeout, sleep_led=1 AND the counter's gated
//      clock STOPS toggling (we probe the internal gated_clk
//      signal to prove zero switching activity during sleep -
//      this is the direct link to "dynamic power = 0 in sleep").
//   3. A press while asleep wakes the chip and increments
//      the counter correctly afterward.
// =============================================================

`timescale 1ns/1ps

module tb_doorbell_top_lowpower;

    reg clk, rst_n, btn_in;
    wire [6:0] seg_out;
    wire led_blink, sleep_led;

    integer errors = 0;
    integer gclk_toggles;

    doorbell_top_lowpower #(
        .DEBOUNCE_BITS (3),
        .BLINK_BITS    (3),
        .IDLE_BITS     (5)
    ) dut (
        .clk       (clk),
        .rst_n     (rst_n),
        .btn_in    (btn_in),
        .seg_out   (seg_out),
        .led_blink (led_blink),
        .sleep_led (sleep_led)
    );

    always #5 clk = ~clk;

    // Monitor toggles on the internal gated clock during sleep
    always @(dut.gated_clk) gclk_toggles = gclk_toggles + 1;

    task press_button;
        begin
            btn_in = 1;
            repeat (10) @(posedge clk);
            btn_in = 0;
            repeat (10) @(posedge clk);
        end
    endtask

    initial begin
        $dumpfile("tb_doorbell_top_lowpower.vcd");
        $dumpvars(0, tb_doorbell_top_lowpower);

        clk = 0; rst_n = 0; btn_in = 0; gclk_toggles = 0;
        #12 rst_n = 1;
        repeat (5) @(posedge clk);

        // TEST 1: starts AWAKE
        if (sleep_led !== 1'b0) begin
            $display("[TEST 1] FAIL: expected AWAKE (sleep_led=0) after reset");
            errors = errors + 1;
        end else begin
            $display("[TEST 1] PASS: AWAKE after reset");
        end

        // TEST 2: a press while awake increments the counter normally
        $display("[TEST 2] Press while awake...");
        press_button;
        if (seg_out !== 7'b0000110) begin // expects '1'
            $display("[TEST 2] FAIL: expected display=1, got %b", seg_out);
            errors = errors + 1;
        end else begin
            $display("[TEST 2] PASS: counter incremented normally while awake");
        end

        // TEST 3: wait for idle timeout -> SLEEP, and gated clock
        // should stop toggling
        $display("[TEST 3] Waiting for idle timeout...");
        repeat (80) @(posedge clk);
        if (sleep_led !== 1'b1) begin
            $display("[TEST 3] FAIL: expected SLEEP (sleep_led=1)");
            errors = errors + 1;
        end else begin
            $display("[TEST 3] PASS: entered SLEEP state");
        end

        // Reset toggle counter, observe for a window
        gclk_toggles = 0;
        repeat (20) @(posedge clk);
        $display("[TEST 3b] Gated clock toggles during 20-cycle sleep window: %0d (expect 0)", gclk_toggles);
        if (gclk_toggles != 0) begin
            $display("[TEST 3b] FAIL: gated clock toggled during sleep - power NOT saved!");
            errors = errors + 1;
        end else begin
            $display("[TEST 3b] PASS: gated clock is silent during sleep");
        end

        // TEST 4: wake up with a press.
        // IMPORTANT TEACHING POINT: because the ICG only updates
        // 'enable' during the LOW phase of clk, the very press
        // that WAKES the FSM may be gated-out for the counter -
        // the counter's clock resumes one cycle too late to catch
        // that same edge. This is a classic clock-gating "wake
        // latency" issue. The chip wakes up correctly, but the
        // press that woke it might not be counted. A SECOND press
        // after wake is correctly counted.
        $display("[TEST 4] Press while asleep (should wake the chip)...");
        press_button;
        repeat (4) @(posedge clk);
        if (sleep_led !== 1'b0) begin
            $display("[TEST 4] FAIL: expected AWAKE after press");
            errors = errors + 1;
        end else begin
            $display("[TEST 4] PASS: chip woke up (sleep_led=0)");
        end

        $display("[TEST 4b] A second press after wake should be counted...");
        press_button;
        repeat (4) @(posedge clk);
        if (seg_out !== 7'b1011011) begin // expects '2'
            $display("[TEST 4b] FAIL: expected display=2, got %b", seg_out);
            errors = errors + 1;
        end else begin
            $display("[TEST 4b] PASS: display=2 after wake + one counted press");
        end

        if (errors == 0)
            $display("\n*** ALL LOW-POWER TESTS PASSED ***");
        else
            $display("\n*** %0d TEST(S) FAILED ***", errors);

        $finish;
    end

endmodule
