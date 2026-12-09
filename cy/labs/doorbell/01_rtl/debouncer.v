// =============================================================
// Chip Yatra - debouncer
// Session 4 (RTL Design): Sequential logic example #1
//
// Concept:
//   A mechanical push-button "bounces" - when pressed, the signal
//   can flicker between 0 and 1 several times within microseconds
//   before settling. If we don't filter this, our counter would
//   increment multiple times for ONE press.
//
// How it works:
//   We sample btn_in every clock cycle. If the input has been
//   STABLE (same value) for 2^CNT_WIDTH consecutive cycles, we
//   update btn_out to match it. Any change in btn_in resets the
//   stability counter.
// =============================================================

module debouncer #(
    parameter CNT_WIDTH = 16
) (
    input  wire clk,
    input  wire rst_n,
    input  wire btn_in,
    output reg  btn_out
);

    reg btn_sync_0, btn_sync_1;     // 2-stage synchronizer (avoids metastability)
    reg [CNT_WIDTH-1:0] stable_cnt;

    // 2-flop synchronizer: btn_in is an external/async signal
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            btn_sync_0 <= 1'b0;
            btn_sync_1 <= 1'b0;
        end else begin
            btn_sync_0 <= btn_in;
            btn_sync_1 <= btn_sync_0;
        end
    end

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            stable_cnt <= {CNT_WIDTH{1'b0}};
            btn_out    <= 1'b0;
        end else if (btn_sync_1 != btn_out) begin
            // Input differs from current output - count stability
            if (stable_cnt == {CNT_WIDTH{1'b1}}) begin
                btn_out    <= btn_sync_1;   // accept new stable value
                stable_cnt <= {CNT_WIDTH{1'b0}};
            end else begin
                stable_cnt <= stable_cnt + 1'b1;
            end
        end else begin
            // Input matches output - reset counter, nothing to do
            stable_cnt <= {CNT_WIDTH{1'b0}};
        end
    end

endmodule
