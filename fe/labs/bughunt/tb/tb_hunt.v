// tb_hunt.v: FE-T1 bug treasure hunt. Eight checks, one per seeded bug.
// Each check that passes prints a code word for the hub. The run stops at
// the first failing check and tells you which file to open next.
// Plain Verilog: Icarus (sh run_hunt.sh) or Verilator --binary --timing.
`timescale 1ns/1ps
module tb_hunt;
    reg clk = 0, rst_n = 0;
    wire [7:0] out_data; wire out_valid, halted, illegal, carry;
    cpu8_top dut (.clk(clk), .rst_n(rst_n), .out_data(out_data), .out_valid(out_valid),
                  .halted(halted), .illegal(illegal), .carry(carry));
    always #5 clk = ~clk;

    reg [7:0] outs [0:15];
    integer nout, cycles, i, stage;
    reg ok = 1;
    always @(posedge clk) if (rst_n && out_valid) begin
        if (nout < 16) outs[nout] = out_data;
        nout = nout + 1;
    end

    reg [79:0] words [1:8];
    initial begin
        words[1] = 80'h081f091f0e776b6b0000;
        words[2] = 80'h121b160e776868000000;
        words[3] = 80'h161b0e19127769690000;
        words[4] = 80'h150f0e0a0f0e776e6e00;
        words[5] = 80'h090e15081f776f6f0000;
        words[6] = 80'h191b080803776c6c0000;
        words[7] = 80'h100f170a776d6d000000;
        words[8] = 80'h1615150a776262000000;
    end

    task clear; begin for (i = 0; i < 256; i = i + 1) dut.u_ram.mem[i] = 8'h00; end endtask
    task put(input [7:0] adr, input [7:0] v); begin dut.u_ram.mem[adr] = v; end endtask
    task run; begin
        nout = 0; cycles = 0;
        @(negedge clk) rst_n = 1;
        while (!halted && cycles < 3000) begin @(posedge clk); cycles = cycles + 1; end
        repeat (2) @(posedge clk);
        #1;
    end endtask
    task reset_cpu; begin rst_n = 0; repeat (2) @(posedge clk); end endtask

    task word(input integer k);
        reg [79:0] w; integer j; reg [7:0] ch;
        begin
            w = words[k];
            $write("  Stage %0d fixed. Code word: ", k);
            for (j = 9; j >= 0; j = j - 1) begin
                ch = w[j*8 +: 8];
                if (ch != 8'h00) $write("%c", ch ^ 8'h5A);
            end
            $write("\n");
        end
    endtask

    task fail(input integer k, input [8*60-1:0] where);
        begin
            $display("  Stage %0d NOT fixed yet. Look in %0s", k, where);
            $display("HUNT: %0d of 8 stages fixed", k - 1);
            ok = 0;
        end
    endtask

    initial begin
        $display("FE-T1 bug hunt: running the checks in order");
        if (ok) begin
            // 1. reset: the first fetch must read address 0
            clear; reset_cpu;
            if (dut.u_core.mem_addr !== 8'h00) fail(1, "pc.v: where does the program start after reset?");
            if (ok) word(1);
        end
        if (ok) begin
            // 2. HALT at address 0: halted = 1, illegal = 0
            clear; put(0, 8'h09); reset_cpu; run;
            if (!halted || illegal) fail(2, "decode.v: HALT (0x09) is treated as something else");
            if (ok) word(2);
        end
        if (ok) begin
            // 3. illegal opcode 0xEE: halted = 1 and illegal = 1
            clear; put(0, 8'hEE); reset_cpu; run;
            if (!halted || illegal !== 1'b1) fail(3, "decode.v: an unknown opcode is not trapped (lint it!)");
            if (ok) word(3);
        end
        if (ok) begin
            // 4. OUT (200) with mem[200] = 0x5A: one output, value 0x5A
            clear; put(0, 8'h08); put(1, 8'd200); put(2, 8'h09); put(200, 8'h5A); reset_cpu; run;
            if (nout != 1 || outs[0] !== 8'h5A) fail(4, "cpu8_core.v: OUT prints the wrong value");
            if (ok) word(4);
        end
        if (ok) begin
            // 5. LDA 200, STA 201, OUT 201: prints 0x5A
            clear; put(0, 8'h00); put(1, 8'd200); put(2, 8'h03); put(3, 8'd201); put(4, 8'h08); put(5, 8'd201);
            put(6, 8'h09); put(200, 8'h5A); reset_cpu; run;
            if (nout != 1 || outs[0] !== 8'h5A) fail(5, "cpu8_core.v: STA stores the wrong register");
            if (ok) word(5);
        end
        if (ok) begin
            // 6. 200 + 100: C = 44 (0x2C) and carry = 1
            clear; put(0, 8'h00); put(1, 8'd200); put(2, 8'h01); put(3, 8'd201); put(4, 8'h05);
            put(5, 8'h04); put(6, 8'd202); put(7, 8'h08); put(8, 8'd202); put(9, 8'h09);
            put(200, 8'd200); put(201, 8'd100); reset_cpu; run;
            if (nout != 1 || outs[0] !== 8'h2C || carry !== 1'b1) fail(6, "alu.v: 200 + 100 should set the carry flag");
            if (ok) word(6);
        end
        if (ok) begin
            // 7. LDD 200 (= 1), JMPDNZ 6 skips OUT 201: only 0x55 is printed
            clear; put(0, 8'h02); put(1, 8'd200); put(2, 8'h07); put(3, 8'd6); put(4, 8'h08); put(5, 8'd201);
            put(6, 8'h08); put(7, 8'd202); put(8, 8'h09);
            put(200, 8'd1); put(201, 8'hAA); put(202, 8'h55); reset_cpu; run;
            if (nout != 1 || outs[0] !== 8'h55) fail(7, "pc.v: JMPDNZ jumps at the wrong time");
            if (ok) word(7);
        end
        if (ok) begin
            // 8. loop: LDD 200 (= 3); loop: OUT 201; DEC; JMPDNZ loop; HALT -> 3 outputs
            clear; put(0, 8'h02); put(1, 8'd200); put(2, 8'h08); put(3, 8'd201); put(4, 8'h06);
            put(5, 8'h07); put(6, 8'd2); put(7, 8'h09); put(200, 8'd3); put(201, 8'h77); reset_cpu; run;
            if (nout != 3) fail(8, "alu.v: the loop runs the wrong number of times");
            if (ok) word(8);
        end
        if (ok) $display("HUNT: 8 of 8 stages fixed. Well done!");
        $finish;
    end
endmodule
