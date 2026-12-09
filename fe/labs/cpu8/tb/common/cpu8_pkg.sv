// cpu8_pkg: reference model (instruction-set simulator) and a constrained
// random program generator for CPU8. Used by Lab 8 and the Lab 9 UVM bench.
package cpu8_pkg;
  typedef enum bit [7:0] {LDA=8'h00, LDB=8'h01, LDD=8'h02, STA=8'h03, STC=8'h04,
                          ADD=8'h05, DEC=8'h06, JNZ=8'h07, OUT=8'h08, HLT=8'h09} op_e;

  function automatic int op_len(bit [7:0] op);
    return (op == ADD || op == DEC || op == HLT) ? 1 : 2;
  endfunction

  // ---------------- reference model ----------------
  class cpu8_iss;
    bit [7:0] mem [256];
    bit [7:0] pc, a, b, c, d;
    bit       carry, halted, illegal;
    bit [7:0] outs[$];
    bit [7:0] trace[$];          // opcodes executed, for coverage
    bit       jnz_taken[$];
    bit [7:0] add_a[$], add_b[$];  // ADD operands, for coverage

    function void load(bit [7:0] image [256]);
      foreach (image[i]) mem[i] = image[i];
      pc = 0; a = 0; b = 0; c = 0; d = 0; carry = 0; halted = 0; illegal = 0;
      outs.delete(); trace.delete(); jnz_taken.delete(); add_a.delete(); add_b.delete();
    endfunction

    function void step();
      bit [7:0] op = mem[pc];
      bit [7:0] x  = mem[8'(pc + 1)];
      trace.push_back(op);
      case (op)
        LDA: begin a = mem[x]; pc += 2; end
        LDB: begin b = mem[x]; pc += 2; end
        LDD: begin d = mem[x]; pc += 2; end
        STA: begin mem[x] = a; pc += 2; end
        STC: begin mem[x] = c; pc += 2; end
        ADD: begin add_a.push_back(a); add_b.push_back(b); {carry, c} = {1'b0, a} + {1'b0, b}; pc += 1; end
        DEC: begin d -= 1; pc += 1; end
        JNZ: begin jnz_taken.push_back(d != 0); pc = (d != 0) ? x : 8'(pc + 2); end
        OUT: begin outs.push_back(mem[x]); pc += 2; end
        HLT: halted = 1;
        default: begin halted = 1; illegal = 1; end
      endcase
    endfunction

    function void run(int max_steps = 100000);
      repeat (max_steps) begin
        if (halted) break;
        step();
      end
    endfunction
  endclass

  // ---------------- random program ----------------
  // Straight-line programs plus forward JMPDNZ, so every program ends.
  // Code lives in 0..127, data in 128..255.
  class cpu8_program;
    rand bit [7:0] ops[];
    rand bit [7:0] opnd[];
    rand bit [7:0] data[128];
    rand int unsigned n;
         bit [7:0] image[256];

    constraint c_len  { n inside {[4:24]}; ops.size() == n; opnd.size() == n; }
    constraint c_ops  { foreach (ops[i]) ops[i] inside {LDA, LDB, LDD, STA, STC, ADD, DEC, JNZ, OUT}; }
    constraint c_mix  { foreach (ops[i]) ops[i] dist {LDA:=3, LDB:=3, LDD:=1, STA:=1, STC:=1, ADD:=3, DEC:=1, JNZ:=1, OUT:=2}; }
    constraint c_addr { foreach (opnd[i]) opnd[i] inside {[128:255]}; }
    constraint c_data { foreach (data[i]) data[i] dist {8'h00:/15, 8'hFF:/15, [8'h01:8'hFE]:/70}; }

    // Assemble: the JNZ operand becomes a forward target; OUT C-cell and HALT are appended.
    function void post_randomize();
      int addr[$]; int pc = 0;
      foreach (image[i]) image[i] = 0;
      foreach (ops[i]) begin addr.push_back(pc); pc += op_len(ops[i]); end
      addr.push_back(pc);                                  // address of the epilogue
      pc = 0;
      foreach (ops[i]) begin
        image[pc] = ops[i];
        if (op_len(ops[i]) == 2)
          image[pc + 1] = (ops[i] == JNZ) ? 8'(addr[$urandom_range(n, i + 1)]) : opnd[i];
        pc += op_len(ops[i]);
      end
      image[pc] = STC; image[pc + 1] = 8'd200;               // store C, then output it
      image[pc + 2] = OUT; image[pc + 3] = 8'd200;
      image[pc + 4] = HLT;
      for (int i = 0; i < 128; i++) if (i + 128 != 200) image[128 + i] = data[i];
    endfunction
  endclass
endpackage
