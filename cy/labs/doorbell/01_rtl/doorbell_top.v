// =============================================================
// Chip Yatra - Smart Doorbell Counter
// Top-level module: doorbell_top
//
// Function:
//  - Debounces a noisy push-button input
//  - Detects each button "press" as a rising edge
//  - Increments a 4-bit visitor counter (wraps 0-9, BCD style)
//  - Decodes counter value to a 7-segment display
//  - Pulses an LED for ~1 clock-domain "blink window" on each press
//  - Implements a simple sleep/wake FSM for low power (Session 6)
//
// I/O Summary (also see docs/spec.md):
//  clk        : system clock
//  rst_n      : active-low asynchronous reset
//  btn_in     : raw push-button input (active-high, noisy)
//  seg_out[6:0] : 7-segment display segments (a-g), active-high
//  led_blink  : LED that pulses briefly on each registered press
//  sleep_led  : indicates chip is in SLEEP (low power) state
// =============================================================

module doorbell_top #(
    parameter DEBOUNCE_BITS = 16,   // debounce counter width
    parameter BLINK_BITS    = 20,   // blink pulse width
    parameter IDLE_BITS     = 24    // idle->sleep timeout width
) (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        btn_in,

    output wire [6:0]  seg_out,
    output wire        led_blink,
    output wire        sleep_led
);

    // ---------------------------------------------------------
    // 1. Button Debouncer
    // ---------------------------------------------------------
    wire btn_clean;
    debouncer #(.CNT_WIDTH(DEBOUNCE_BITS)) u_debounce (
        .clk      (clk),
        .rst_n    (rst_n),
        .btn_in   (btn_in),
        .btn_out  (btn_clean)
    );

    // ---------------------------------------------------------
    // 2. Edge Detector (rising edge = one "press" event)
    // ---------------------------------------------------------
    wire press_pulse;
    edge_detector u_edge (
        .clk        (clk),
        .rst_n      (rst_n),
        .sig_in     (btn_clean),
        .rise_pulse (press_pulse)
    );

    // ---------------------------------------------------------
    // 3. Visitor Counter (0-9, BCD wrap)
    // ---------------------------------------------------------
    wire [3:0] count_val;
    bcd_counter u_counter (
        .clk      (clk),
        .rst_n    (rst_n),
        .inc      (press_pulse),
        .count    (count_val)
    );

    // ---------------------------------------------------------
    // 4. 7-Segment Decoder
    // ---------------------------------------------------------
    seg7_decoder u_decoder (
        .bcd_in  (count_val),
        .seg_out (seg_out)
    );

    // ---------------------------------------------------------
    // 5. LED Blink Pulse Generator
    // ---------------------------------------------------------
    blink_pulse #(.CNT_WIDTH(BLINK_BITS)) u_blink (
        .clk     (clk),
        .rst_n   (rst_n),
        .trigger (press_pulse),
        .pulse   (led_blink)
    );

    // ---------------------------------------------------------
    // 6. Sleep/Wake FSM (Low Power - Session 6)
    // ---------------------------------------------------------
    sleep_fsm #(.IDLE_BITS(IDLE_BITS)) u_sleep (
        .clk        (clk),
        .rst_n      (rst_n),
        .activity   (press_pulse),
        .sleep_out  (sleep_led)
    );

endmodule
