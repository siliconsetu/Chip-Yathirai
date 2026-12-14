// Chip Yathirai CY Lab 1 starter (stretch task): the 7-segment decoder (spec FR3).
// seg_out = {g,f,e,d,c,b,a}, active-high (1 = segment on). Digits 0 and 1 are done for you.
// Draw each digit on paper first, then write its 7 bits.
//      a
//    f   b
//      g
//    e   c
//      d
module seg7_decoder (
    input  wire [3:0] bcd_in,
    output reg  [6:0] seg_out   // {g,f,e,d,c,b,a}
);

    always @(*) begin
        case (bcd_in)
            4'd0: seg_out = 7'b0111111; // 0: a b c d e f on, g off
            4'd1: seg_out = 7'b0000110; // 1: b c on
            // TODO: digits 2 to 9
            default: seg_out = 7'b0000000; // blank for 10 to 15
        endcase
    end

endmodule
