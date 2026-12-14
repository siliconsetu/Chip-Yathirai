// cpu8_core.v: CPU8 split into blocks for the FE-T1 bug hunt.
// Same ports and behaviour as fe/labs/cpu8/rtl/cpu8_core.v.
// Blocks: alu.v (ADD, DEC), pc.v (program counter), decode.v (decoder),
// and this file (registers, memory control, control FSM).
`default_nettype none
module cpu8_core (
    input  wire       clk,
    input  wire       rst_n,
    output reg  [7:0] mem_addr,
    output reg        mem_we,
    output reg  [7:0] mem_wdata,
    input  wire [7:0] mem_rdata,
    output reg  [7:0] out_data,
    output reg        out_valid,
    output reg        halted,
    output reg        illegal,
    output reg        carry
);
    localparam [7:0] OP_LDA = 8'h00, OP_LDB = 8'h01, OP_LDD = 8'h02, OP_STA = 8'h03,
                     OP_ADD = 8'h05, OP_DEC = 8'h06;
    localparam [2:0] S_FETCH = 3'd0, S_IR = 3'd1, S_DEC = 3'd2, S_OPND = 3'd3,
                     S_MRD = 3'd4, S_MDAT = 3'd5, S_MWR = 3'd6, S_HALT = 3'd7;

    reg  [2:0] state;
    reg  [7:0] ar, ir, a, b, c, d;
    wire [7:0] pc_q, pc_next1, sum, dec_out;
    wire       cout, one_byte, is_halt, is_illegal, is_store, is_jnz;

    alu    u_alu (.a(a), .b(b), .d(d), .sum(sum), .cout(cout), .dec_out(dec_out));
    decode u_dec (.ir(ir), .one_byte(one_byte), .is_halt(is_halt), .is_illegal(is_illegal),
                  .is_store(is_store), .is_jnz(is_jnz));

    // PC control: step after a 1-byte op, before the operand, and at the end of a 2-byte op
    wire pc_inc = (state == S_DEC  && !is_halt && !is_illegal) ||
                  (state == S_MDAT) || (state == S_MWR);
    wire pc_jnz = (state == S_OPND && is_jnz);
    pc u_pc (.clk(clk), .rst_n(rst_n), .inc(pc_inc), .jnz(pc_jnz), .d(d), .target(mem_rdata),
             .pc_q(pc_q), .pc_next1(pc_next1));

    always @(*) begin
        mem_we    = 1'b0;
        mem_wdata = 8'h00;
        case (state)
            S_FETCH: mem_addr = pc_q;
            S_DEC:   mem_addr = pc_next1;
            S_MRD:   mem_addr = ar;
            S_MWR: begin
                mem_addr  = ar;
                mem_we    = 1'b1;
                mem_wdata = (ir == OP_STA) ? a : c;
            end
            default: mem_addr = pc_q;
        endcase
    end

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state <= S_FETCH;
            ar <= 8'h00; ir <= 8'h00;
            a <= 8'h00; b <= 8'h00; c <= 8'h00; d <= 8'h00;
            out_data <= 8'h00; out_valid <= 1'b0;
            halted <= 1'b0; illegal <= 1'b0; carry <= 1'b0;
        end else begin
            out_valid <= 1'b0;
            case (state)
                S_FETCH: state <= S_IR;
                S_IR: begin ir <= mem_rdata; state <= S_DEC; end
                S_DEC: begin
                    if (is_illegal)    begin halted <= 1'b1; illegal <= 1'b1; state <= S_HALT; end
                    else if (is_halt)  begin halted <= 1'b1; state <= S_HALT; end
                    else if (one_byte) begin
                        if (ir == OP_ADD) begin c <= sum; carry <= cout; end
                        if (ir == OP_DEC) d <= dec_out;
                        state <= S_FETCH;
                    end
                    else state <= S_OPND;
                end
                S_OPND: begin
                    ar <= mem_rdata;
                    if (is_jnz)        state <= S_FETCH;
                    else if (is_store) state <= S_MWR;
                    else               state <= S_MRD;
                end
                S_MRD: state <= S_MDAT;
                S_MDAT: begin
                    case (ir)
                        OP_LDA:  a <= mem_rdata;
                        OP_LDB:  b <= mem_rdata;
                        OP_LDD:  d <= mem_rdata;
                        default: begin out_data <= mem_rdata; out_valid <= 1'b1; end   // OUT
                    endcase
                    state <= S_FETCH;
                end
                S_MWR:   state <= S_FETCH;
                default: state <= S_HALT;
            endcase
        end
    end
endmodule
`default_nettype wire
