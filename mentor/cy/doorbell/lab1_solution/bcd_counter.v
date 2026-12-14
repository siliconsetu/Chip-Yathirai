// =============================================================
// Chip Yatra - bcd_counter
// Session 4 (RTL Design): Sequential logic example #3 (memory!)
//
// Concept:
//   This is our "visitor counter". It counts 0,1,2,...,9,0,1,...
//   This is the first block that has REAL MEMORY - it remembers
//   its value across clock cycles, unlike combinational logic
//   which has no memory at all.
//
// How it works:
//   On every 'inc' pulse (1 clock wide), increment count by 1.
//   If count reaches 9, wrap back to 0 on the next increment.
// =============================================================

module bcd_counter (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       inc,
    output reg  [3:0] count
);

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            count <= 4'd0;
        else if (inc) begin
            if (count == 4'd9)
                count <= 4'd0;
            else
                count <= count + 4'd1;
        end
    end

endmodule
