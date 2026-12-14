// decode.v: CPU8 instruction decoder (combinational).
`default_nettype none
module decode (
    input  wire [7:0] ir,
    output reg        one_byte,   // ADD, DEC: finish in the decode state
    output reg        is_halt,
    output reg        is_illegal,
    output reg        is_store,   // STA, STC
    output reg        is_jnz
);
    always @(*) begin
        one_byte = 1'b0; is_halt = 1'b0; is_illegal = 1'b0; is_store = 1'b0; is_jnz = 1'b0;
        case (ir)
            8'h00, 8'h01, 8'h02, 8'h08: ;              // LDA, LDB, LDD, OUT
            8'h03, 8'h04: is_store   = 1'b1;           // STA, STC
            8'h05, 8'h06: one_byte   = 1'b1;           // ADD, DEC
            8'h07:        is_jnz     = 1'b1;           // JMPDNZ
            8'h09:        is_halt    = 1'b1;           // HALT
            default:      is_illegal = 1'b1;
        endcase
    end
endmodule
`default_nettype wire
