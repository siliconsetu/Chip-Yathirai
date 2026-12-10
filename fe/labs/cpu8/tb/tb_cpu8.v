// Self-checking testbench for cpu8_top. Plain Verilog: runs on Icarus and
// on Verilator 5 (--binary --timing). Runs the role-play Fibonacci program
// for 0..14 iterations and checks the OUT value against a model, then checks
// that an illegal opcode halts the CPU.
`timescale 1ns/1ps
module tb_cpu8;
    reg clk = 0, rst_n = 0;
    wire [7:0] out_data; wire out_valid, halted, illegal, carry;
    integer errors = 0, n, outs, cycles, k;
    reg [7:0] f1, f2, f3; reg exp_carry;

    cpu8_top #(.INIT("prog/fibonacci.hex")) dut (.clk(clk), .rst_n(rst_n), .out_data(out_data),
        .out_valid(out_valid), .halted(halted), .illegal(illegal), .carry(carry));

    always #5 clk = ~clk;
    always @(posedge clk) if (out_valid) outs = outs + 1;

    task run(input [7:0] iters, input [7:0] op18);
        begin
            rst_n = 0;
            dut.u_ram.mem[100] = iters; dut.u_ram.mem[101] = 8'd1; dut.u_ram.mem[102] = 8'd1;
            dut.u_ram.mem[18] = op18;
            outs = 0; cycles = 0;
            repeat (2) @(posedge clk);
            #1 rst_n = 1;
            while (!halted && cycles < 50000) begin @(posedge clk); cycles = cycles + 1; end
            #1;
        end
    endtask

    initial begin
        for (n = 0; n <= 14; n = n + 1) begin
            // model: DEC happens before the zero test, so 0 means 256 passes
            f1 = 1; f2 = 1; exp_carry = 0;
            for (k = 0; k < ((n == 0) ? 256 : n); k = k + 1) begin
                {exp_carry, f3} = {1'b0, f1} + {1'b0, f2}; f1 = f2; f2 = f3;
            end
            if ($test$plusargs("inject_failure") && n == 3) f2 = f2 ^ 8'h01;  // negative control
            run(n[7:0], 8'h09);
            if (!halted || illegal || outs != 1 || out_data !== f2 || carry !== exp_carry) begin
                $display("FAIL iterations=%0d: out=%0d expected=%0d outs=%0d carry=%b/%b halted=%b illegal=%b cycles=%0d",
                         n, out_data, f2, outs, carry, exp_carry, halted, illegal, cycles);
                errors = errors + 1;
            end else
                $display("PASS iterations=%0d: out=%0d carry=%b cycles=%0d", n, out_data, carry, cycles);
        end
        run(8'd3, 8'hFF);
        if (!halted || !illegal) begin $display("FAIL illegal opcode not trapped"); errors = errors + 1; end
        else $display("PASS illegal opcode 0xFF halts with illegal=1");
        if (errors == 0) $display("ALL TESTS PASSED");
        else $display("TESTS FAILED: %0d", errors);
        $finish;
    end
endmodule
