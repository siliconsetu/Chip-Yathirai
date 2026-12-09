// =============================================================
// Chip Yatra - Low Power Variant
// Session 6 (Low Power Design): Clock Gating
//
// Concept:
//   Clock gating = stop toggling the clock to a block of logic
//   when it's not needed. Since dynamic power is proportional to
//   how often signals switch (P = C * V^2 * f), if the counter's
//   clock never toggles while we sleep, the counter burns ZERO
//   dynamic power during sleep.
//
// THE COMMON MISTAKE (naive gating):
//   gated_clk = clk & enable;
//   This is DANGEROUS: if 'enable' changes while clk = 1, you
//   get a "glitch" - a short, unintended extra clock pulse that
//   can corrupt the counter's state. This is why simple AND-gate
//   clock gating is a classic interview "what's wrong with this
//   circuit?" question.
//
// THE CORRECT WAY (clock_gate_icg below):
//   An Integrated Clock Gate (ICG) is a small latch-based cell
//   that only allows 'enable' to change while clk = 0. This
//   guarantees gated_clk has no glitches. Real standard-cell
//   libraries (including Sky130) provide pre-verified ICG cells;
//   here we model the behavior in RTL for teaching purposes.
// =============================================================

module clock_gate_icg (
    input  wire clk_in,
    input  wire enable,     // 1 = clock passes through, 0 = gated low
    output wire clk_out
);

    reg en_latched;

    // Latch 'enable' only on the LOW phase of clk_in, so any
    // change in 'enable' cannot create a glitch on clk_out.
    always @(*) begin
        if (!clk_in)
            en_latched = enable;
    end

    assign clk_out = clk_in & en_latched;

endmodule


// =============================================================
// doorbell_top_lowpower
// Same function as doorbell_top, but the counter/display logic
// runs on a GATED clock that is disabled while sleep_out = 1.
// The sleep_fsm itself MUST stay on the ungated clock (it needs
// to keep counting idle time and detect wake-up events!).
// =============================================================

module doorbell_top_lowpower #(
    parameter DEBOUNCE_BITS = 16,
    parameter BLINK_BITS    = 20,
    parameter IDLE_BITS     = 24
) (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        btn_in,

    output wire [6:0]  seg_out,
    output wire        led_blink,
    output wire        sleep_led
);

    wire btn_clean;
    wire press_pulse;
    wire [3:0] count_val;
    wire gated_clk;

    debouncer #(.CNT_WIDTH(DEBOUNCE_BITS)) u_debounce (
        .clk     (clk),
        .rst_n   (rst_n),
        .btn_in  (btn_in),
        .btn_out (btn_clean)
    );

    edge_detector u_edge (
        .clk        (clk),
        .rst_n      (rst_n),
        .sig_in     (btn_clean),
        .rise_pulse (press_pulse)
    );

    // ---------------------------------------------------------
    // Sleep FSM ALWAYS runs on the real clock - it is the thing
    // that wakes the chip up, so it cannot itself be gated off!
    // ---------------------------------------------------------
    sleep_fsm #(.IDLE_BITS(IDLE_BITS)) u_sleep (
        .clk       (clk),
        .rst_n     (rst_n),
        .activity  (press_pulse),
        .sleep_out (sleep_led)
    );

    // ---------------------------------------------------------
    // Gate the clock for the counter + display logic.
    // enable = ~sleep_led  ->  clock flows only when AWAKE.
    // ---------------------------------------------------------
    clock_gate_icg u_icg (
        .clk_in  (clk),
        .enable  (~sleep_led),
        .clk_out (gated_clk)
    );

    bcd_counter u_counter (
        .clk    (gated_clk),
        .rst_n  (rst_n),
        .inc    (press_pulse),
        .count  (count_val)
    );

    seg7_decoder u_decoder (
        .bcd_in  (count_val),
        .seg_out (seg_out)
    );

    blink_pulse #(.CNT_WIDTH(BLINK_BITS)) u_blink (
        .clk     (gated_clk),
        .rst_n   (rst_n),
        .trigger (press_pulse),
        .pulse   (led_blink)
    );

endmodule
