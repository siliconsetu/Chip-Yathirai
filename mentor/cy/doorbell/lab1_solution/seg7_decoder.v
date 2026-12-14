// =============================================================
// Chip Yatra - seg7_decoder
// Session 4 (RTL Design): Combinational logic example
//
// Concept:
//   This is PURE COMBINATIONAL LOGIC - the output depends ONLY
//   on the current input, with NO memory. It's a "lookup table":
//   given a 4-bit BCD digit (0-9), output the 7 segment signals
//   (a,b,c,d,e,f,g) needed to light up that digit on a common
//   7-segment display.
//
// Segment bit order: seg_out = {g,f,e,d,c,b,a}
// Active-HIGH: 1 = segment ON.
//
//      a
//    -----
//   |     |
//  f|     |b
//   |  g  |
//    -----
//   |     |
//  e|     |c
//   |     |
//    -----
//      d
// =============================================================

module seg7_decoder (
    input  wire [3:0] bcd_in,
    output reg  [6:0] seg_out   // {g,f,e,d,c,b,a}
);

    always @(*) begin
        case (bcd_in)
            4'd0: seg_out = 7'b0111111; // 0
            4'd1: seg_out = 7'b0000110; // 1
            4'd2: seg_out = 7'b1011011; // 2
            4'd3: seg_out = 7'b1001111; // 3
            4'd4: seg_out = 7'b1100110; // 4
            4'd5: seg_out = 7'b1101101; // 5
            4'd6: seg_out = 7'b1111101; // 6
            4'd7: seg_out = 7'b0000111; // 7
            4'd8: seg_out = 7'b1111111; // 8
            4'd9: seg_out = 7'b1101111; // 9
            default: seg_out = 7'b0000000; // blank for invalid input
        endcase
    end

endmodule
