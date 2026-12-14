// Lab 7 reference refactor: ADD split over two cycles (logic depth 15 -> 10).
// cpu8_core: 8-bit multi-cycle CPU for the Chip Yathirai Front End case study.
// The instruction set follows the "CPU Role Play" cards, plus HALT (0x09).
// Von Neumann: one 256 x 8 memory holds program and data; synchronous read
// (data is valid on the cycle after the address is presented).
//
//  Opcode  Bytes  Assembly            Action
//  0x00    2      LOAD (a) -> A       A <= mem[a]
//  0x01    2      LOAD (a) -> B       B <= mem[a]
//  0x02    2      LOAD (a) -> D       D <= mem[a]
//  0x03    2      LOAD A -> (a)       mem[a] <= A
//  0x04    2      LOAD C -> (a)       mem[a] <= C
//  0x05    1      ADD A,B -> C        C <= A + B   (carry flag set on overflow)
//  0x06    1      DEC D               D <= D - 1
//  0x07    2      JMPDNZ a            if (D != 0) PC <= a
//  0x08    2      OUT (a)             out_data <= mem[a], out_valid pulses
//  0x09    1      HALT                stop; halted = 1
//  other          (illegal)           stop; halted = 1, illegal = 1
`default_nettype none
module cpu8_core (
    input  wire       clk,
    input  wire       rst_n,
    // memory port
    output reg  [7:0] mem_addr,
    output reg        mem_we,
    output reg  [7:0] mem_wdata,
    input  wire [7:0] mem_rdata,
    // output port and status
    output reg  [7:0] out_data,
    output reg        out_valid,
    output reg        halted,
    output reg        illegal,
    output reg        carry
);
    localparam [7:0] OP_LDA = 8'h00, OP_LDB = 8'h01, OP_LDD = 8'h02, OP_STA = 8'h03,
                     OP_STC = 8'h04, OP_ADD = 8'h05, OP_DEC = 8'h06, OP_JNZ = 8'h07,
                     OP_OUT = 8'h08, OP_HLT = 8'h09;

    localparam [2:0] S_FETCH = 3'd0,  // present PC
                     S_IR    = 3'd1,  // capture opcode
                     S_DEC   = 3'd2,  // decode; 1-byte ops finish, else request operand
                     S_OPND  = 3'd3,  // capture operand into AR
                     S_MRD   = 3'd4,  // present AR for a data read
                     S_MDAT  = 3'd5,  // capture data
                     S_MWR   = 3'd6,  // write register to mem[AR]
                     S_HALT  = 3'd7;

    reg [2:0] state;
    reg [7:0] pc, ar, ir;
    reg [7:0] a, b, c, d;
    reg       c4;                                    // Lab 7: carry out of the low nibble

    // memory address / write control (combinational from state)
    always @(*) begin
        mem_we    = 1'b0;
        mem_wdata = 8'h00;
        case (state)
            S_FETCH: mem_addr = pc;
            S_DEC:   mem_addr = pc + 8'd1;          // operand byte
            S_MRD:   mem_addr = ar;
            S_MWR: begin
                mem_addr  = ar;
                mem_we    = 1'b1;
                mem_wdata = (ir == OP_STA) ? a : c;
            end
            default: mem_addr = pc;
        endcase
    end

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state <= S_FETCH;
            pc <= 8'h00; ar <= 8'h00; ir <= 8'h00;
            a <= 8'h00; b <= 8'h00; c <= 8'h00; d <= 8'h00;
            out_data <= 8'h00; out_valid <= 1'b0; c4 <= 1'b0;
            halted <= 1'b0; illegal <= 1'b0; carry <= 1'b0;
        end else begin
            out_valid <= 1'b0;
            case (state)
                S_FETCH: state <= S_IR;
                S_IR: begin
                    ir    <= mem_rdata;
                    state <= S_DEC;
                end
                S_DEC: begin
                    case (ir)
                        OP_ADD: begin
                            // Lab 7 refactor: add the low nibble now, the high nibble
                            // next cycle (in S_MRD), so each cycle has a 4-bit carry chain.
                            {c4, c[3:0]} <= {1'b0, a[3:0]} + {1'b0, b[3:0]};
                            state <= S_MRD;
                        end
                        OP_DEC: begin
                            d     <= d - 8'd1;
                            pc    <= pc + 8'd1;
                            state <= S_FETCH;
                        end
                        OP_HLT: begin
                            halted <= 1'b1;
                            state  <= S_HALT;
                        end
                        OP_LDA, OP_LDB, OP_LDD, OP_STA, OP_STC, OP_JNZ, OP_OUT: begin
                            pc    <= pc + 8'd1;             // now points at the operand
                            state <= S_OPND;
                        end
                        default: begin
                            halted  <= 1'b1;
                            illegal <= 1'b1;
                            state   <= S_HALT;
                        end
                    endcase
                end
                S_OPND: begin
                    ar <= mem_rdata;
                    if (ir == OP_JNZ) begin
                        pc    <= (d != 8'd0) ? mem_rdata : pc + 8'd1;
                        state <= S_FETCH;
                    end else if (ir == OP_STA || ir == OP_STC) begin
                        state <= S_MWR;
                    end else begin
                        state <= S_MRD;
                    end
                end
                S_MRD: begin
                    if (ir == OP_ADD) begin                  // second half of ADD
                        {carry, c[7:4]} <= {1'b0, a[7:4]} + {1'b0, b[7:4]} + {4'b0, c4};
                        pc    <= pc + 8'd1;
                        state <= S_FETCH;
                    end else
                        state <= S_MDAT;
                end
                S_MDAT: begin
                    case (ir)
                        OP_LDA:  a <= mem_rdata;
                        OP_LDB:  b <= mem_rdata;
                        OP_LDD:  d <= mem_rdata;
                        default: begin                       // OP_OUT
                            out_data  <= mem_rdata;
                            out_valid <= 1'b1;
                        end
                    endcase
                    pc    <= pc + 8'd1;
                    state <= S_FETCH;
                end
                S_MWR: begin
                    pc    <= pc + 8'd1;
                    state <= S_FETCH;
                end
                default: state <= S_HALT;                    // S_HALT: stay
            endcase
        end
    end
endmodule
`default_nettype wire
