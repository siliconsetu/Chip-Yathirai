// pc.v: CPU8 program counter. Steps by one, or loads a jump target.
`default_nettype none
module pc (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       inc,        // PC <= PC + 1
    input  wire       jnz,        // JMPDNZ operand cycle
    input  wire [7:0] d,          // loop counter, tested by JMPDNZ
    input  wire [7:0] target,     // jump address (operand byte)
    output reg  [7:0] pc_q,
    output wire [7:0] pc_next1    // PC + 1, for the operand fetch
);
    assign pc_next1 = pc_q + 8'd1;
    wire take = (d == 8'd0);
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)            pc_q <= 8'h01;
        else if (jnz)          pc_q <= take ? target : pc_next1;
        else if (inc)          pc_q <= pc_next1;
    end
endmodule
`default_nettype wire
