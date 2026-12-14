// ram256: 256 x 8 synchronous RAM, one port. Read data is valid one cycle
// after the address. Optional $readmemh image.
`default_nettype none
module ram256 #(parameter INIT = "") (
    input  wire       clk,
    input  wire [7:0] addr,
    input  wire       we,
    input  wire [7:0] wdata,
    output reg  [7:0] rdata
);
    reg [7:0] mem [0:255];
    integer i;
    initial begin
        for (i = 0; i < 256; i = i + 1) mem[i] = 8'h00;
        if (INIT != "") $readmemh(INIT, mem);
    end
    always @(posedge clk) begin
        if (we) mem[addr] <= wdata;
        rdata <= mem[addr];
    end
endmodule
`default_nettype wire
