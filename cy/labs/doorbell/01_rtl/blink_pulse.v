// =============================================================
// Chip Yatra - blink_pulse
// Session 4 (RTL Design): Sequential logic - one-shot timer
//
// Concept:
//   When 'trigger' pulses high for 1 cycle, hold 'pulse' high
//   for 2^CNT_WIDTH clock cycles, then turn off automatically.
//   This is the "doorbell rang!" LED indicator.
// =============================================================

module blink_pulse #(
    parameter CNT_WIDTH = 20
) (
    input  wire clk,
    input  wire rst_n,
    input  wire trigger,
    output reg  pulse
);

    reg [CNT_WIDTH-1:0] cnt;
    reg running;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            cnt     <= {CNT_WIDTH{1'b0}};
            running <= 1'b0;
            pulse   <= 1'b0;
        end else if (trigger) begin
            // (Re)start the pulse window
            cnt     <= {CNT_WIDTH{1'b0}};
            running <= 1'b1;
            pulse   <= 1'b1;
        end else if (running) begin
            if (cnt == {CNT_WIDTH{1'b1}}) begin
                running <= 1'b0;
                pulse   <= 1'b0;
            end else begin
                cnt <= cnt + 1'b1;
            end
        end
    end

endmodule
