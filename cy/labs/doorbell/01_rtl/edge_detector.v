// =============================================================
// Chip Yatra - edge_detector
// Session 4 (RTL Design): Sequential logic example #2
//
// Concept:
//   We want ONE pulse (1 clock cycle) every time sig_in goes
//   from 0 -> 1 ("rising edge" = a button press). Without this,
//   the counter would keep incrementing for as long as the
//   button is held down.
//
// How it works:
//   Store the previous value of sig_in. Rising edge is detected
//   when current value = 1 AND previous value = 0.
// =============================================================

module edge_detector (
    input  wire clk,
    input  wire rst_n,
    input  wire sig_in,
    output wire rise_pulse
);

    reg sig_prev;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            sig_prev <= 1'b0;
        else
            sig_prev <= sig_in;
    end

    assign rise_pulse = sig_in & ~sig_prev;

endmodule
