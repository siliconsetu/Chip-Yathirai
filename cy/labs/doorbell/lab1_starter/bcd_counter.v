// Chip Yathirai CY Lab 1 starter: the visitor counter (spec FR2).
// Fill in the TODO. Keep the port list exactly as it is: the testbench depends on it.
//   - rst_n low (active-low, asynchronous): count goes to 0
//   - inc high for one clock: count goes up by 1
//   - after 9, the next inc wraps count back to 0
module bcd_counter (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       inc,
    output reg  [3:0] count
);

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            count <= 4'd0;
        else begin
            // TODO: when inc is high, count up by 1 and wrap 9 -> 0.
            //       When inc is low, hold the value.
        end
    end

endmodule
