// =============================================================
// Chip Yathirai - CY verification session
// tb_doorbell_common.vh : the common testbench frame
//
// Every testbench in this folder `includes this file inside its
// module. It is the same frame as 02_testbenches/tb_doorbell_top.v:
//   1. DUT with small parameters (so the simulation is fast)
//   2. 100 MHz clock
//   3. Stimulus tasks   : press, bounce_press, glitch, idle, do_reset
//   4. Reference model  : exp_count (what the display SHOULD show)
//   5. Checker tasks    : check_digit, check_count, check_flag
//   6. One summary line : ALL ... CHECKS PASSED  or  ... FAILED
// If logf is non-zero, every check is also written to that file.
// =============================================================

    reg        clk = 0, rst_n = 0, btn_in = 0;
    wire [6:0] seg_out;
    wire       led_blink, sleep_led;

    // Small parameters for simulation (spec section 5)
    //   debounce: input must be stable 8 clocks
    //   blink   : LED stays on about 8 clocks
    //   idle    : 64 clocks with no press -> SLEEP
    localparam DEB = 3, BLK = 3, IDL = 6;

    doorbell_top #(
        .DEBOUNCE_BITS (DEB),
        .BLINK_BITS    (BLK),
        .IDLE_BITS     (IDL)
    ) dut (
        .clk       (clk),
        .rst_n     (rst_n),
        .btn_in    (btn_in),
        .seg_out   (seg_out),
        .led_blink (led_blink),
        .sleep_led (sleep_led)
    );

    always #5 clk = ~clk;                      // 100 MHz clock

    integer errors    = 0;                     // failed checks
    integer checks    = 0;                     // all checks
    integer exp_count = 0;                     // reference model: visitor count 0..9
    integer logf      = 0;                     // file output handle (0 = screen only)
    reg     blink_seen = 0;                    // did the last press blink the LED?
    integer blinks = 0;                        // LED blinks seen so far
    reg     led_q  = 0;

    always @(posedge clk) begin                // count LED rising edges
        if (led_blink && !led_q) blinks = blinks + 1;
        led_q = led_blink;
    end

    // ---------------- 7-segment helpers ----------------------
    // {g,f,e,d,c,b,a}, active-high (spec section 4)
    function [6:0] seg_of(input integer d);
        case (d)
            0: seg_of = 7'b0111111;   1: seg_of = 7'b0000110;
            2: seg_of = 7'b1011011;   3: seg_of = 7'b1001111;
            4: seg_of = 7'b1100110;   5: seg_of = 7'b1101101;
            6: seg_of = 7'b1111101;   7: seg_of = 7'b0000111;
            8: seg_of = 7'b1111111;   9: seg_of = 7'b1101111;
            default: seg_of = 7'b0000000;
        endcase
    endfunction

    function integer digit_of(input [6:0] s);  // -1 = not a digit
        integer k;
        begin
            digit_of = -1;
            for (k = 0; k < 10; k = k + 1)
                if (s === seg_of(k)) digit_of = k;
        end
    endfunction

    // ---------------- Stimulus tasks -------------------------
    // Inputs change 1 ns after the clock edge (no races).
    task idle(input integer n);                // button released n clocks
        begin btn_in = 0; repeat (n) @(posedge clk); #1; end
    endtask

    task press(input integer hold, input integer gap);   // one real press
        integer b0;
        begin
            b0 = blinks;
            btn_in = 1; repeat (hold) @(posedge clk); #1;
            btn_in = 0; repeat (gap)  @(posedge clk); #1;
            blink_seen = (blinks > b0);
            exp_count = (exp_count + 1) % 10;  // reference model
        end
    endtask

    task bounce_press(input integer hold, input integer gap);  // noisy press
        integer k;
        begin
            for (k = 0; k < 4; k = k + 1) begin  // contact bounces 4 times
                btn_in = 1; repeat (1 + k % 2) @(posedge clk); #1;
                btn_in = 0; repeat (1 + k % 3) @(posedge clk); #1;
            end
            press(hold, gap);                  // then settles: ONE press
        end
    endtask

    task glitch(input integer n);              // noise: shorter than debounce
        begin
            btn_in = 1; repeat (n) @(posedge clk); #1;
            btn_in = 0; repeat (12) @(posedge clk); #1;
        end                                    // no change to exp_count
    endtask

    task do_reset;
        begin
            rst_n = 0; repeat (2) @(posedge clk); #1;
            rst_n = 1; repeat (2) @(posedge clk); #1;
            exp_count = 0;
        end
    endtask

    // ---------------- Checker tasks --------------------------
    task log_check(input ok, input [8*40-1:0] what,
                   input integer expected, input integer got);
        begin
            checks = checks + 1;
            if (!ok) begin
                errors = errors + 1;
                $display("  FAIL %0s: expected %0d, got %0d  (t=%0t)", what, expected, got, $time);
            end else if (logf == 0)
                $display("  ok   %0s: %0d", what, got);
            if (logf != 0)
                $fdisplay(logf, "%0t,%0s,%0s,%0d,%0d", $time, ok ? "PASS" : "FAIL",
                          what, expected, got);
        end
    endtask

    task check_digit(input integer expected, input [8*40-1:0] what);
        log_check(seg_out === seg_of(expected), what, expected, digit_of(seg_out));
    endtask

    task check_count(input [8*40-1:0] what);   // compare with the reference model
        check_digit(exp_count, what);
    endtask

    task check_flag(input actual, input expected, input [8*40-1:0] what);
        log_check(actual === expected, what, expected, actual);
    endtask

    task report;
        begin
            if (errors == 0) $display("\n*** ALL %0d CHECKS PASSED ***", checks);
            else             $display("\n*** %0d OF %0d CHECK(S) FAILED ***", errors, checks);
        end
    endtask
