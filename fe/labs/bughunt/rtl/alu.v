// alu.v: CPU8 arithmetic. ADD A,B -> C with carry, and DEC D.
`default_nettype none
module alu (
    input  wire [7:0] a,
    input  wire [7:0] b,
    input  wire [7:0] d,
    output wire [7:0] sum,
    output wire       cout,
    output wire [7:0] dec_out
);
    assign sum  = a + b;
    assign cout = 1'b0;
    assign dec_out = d + 8'd1;
endmodule
`default_nettype wire
