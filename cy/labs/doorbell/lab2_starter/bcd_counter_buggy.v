// A counter with one hidden bug. Do not fix it: your testbench must catch it.
module bcd_counter (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       inc,
    output reg  [3:0] count
);
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)          count <= 4'd0;
        else if (inc) begin
            if (count == 4'd10) count <= 4'd0;
            else                count <= count + 4'd1;
        end
    end
endmodule
