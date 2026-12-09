// cpu8_uvm_pkg: UVM environment for CPU8 (Lab 9 reference solution).
// item = one random program; driver loads it and runs the CPU to HALT;
// monitor reports OUT values and the final flags; scoreboard runs the
// reference model on the same program and compares; coverage samples the
// executed instruction trace.
package cpu8_uvm_pkg;
  import uvm_pkg::*;
  import cpu8_pkg::*;

  // ---------------- transaction ----------------
  class cpu8_item extends uvm_sequence_item;
    `uvm_object_utils(cpu8_item)
    rand cpu8_program prog;
    function new(string name = "cpu8_item"); super.new(name); prog = new(); endfunction
  endclass

  class cpu8_result extends uvm_object;
    `uvm_object_utils(cpu8_result)
    bit [7:0] outs[$];
    bit       carry, illegal, timeout;
    function new(string name = "cpu8_result"); super.new(name); endfunction
  endclass

  // ---------------- sequence ----------------
  class cpu8_rand_seq extends uvm_sequence #(cpu8_item);
    `uvm_object_utils(cpu8_rand_seq)
    int unsigned count = 50;
    function new(string name = "cpu8_rand_seq"); super.new(name); endfunction
    task body();
      repeat (count) begin
        cpu8_item it = cpu8_item::type_id::create("it");
        start_item(it);
        if (!it.prog.randomize()) `uvm_fatal("RAND", "program randomize failed (is z3 installed?)")
        finish_item(it);
      end
    endtask
  endclass

  // ---------------- driver ----------------
  class cpu8_driver extends uvm_driver #(cpu8_item);
    `uvm_component_utils(cpu8_driver)
    virtual cpu8_if vif;
    uvm_analysis_port #(cpu8_item) stim_ap;     // tells the scoreboard what was run
    function new(string name, uvm_component parent); super.new(name, parent); stim_ap = new("stim_ap", this); endfunction
    function void build_phase(uvm_phase phase);
      if (!uvm_config_db#(virtual cpu8_if)::get(this, "", "vif", vif)) `uvm_fatal("VIF", "no vif")
    endfunction
    task run_phase(uvm_phase phase);
      forever begin
        seq_item_port.get_next_item(req);
        vif.rst_n <= 1'b0;
        repeat (2) @(posedge vif.clk);
        vif.load(req.prog.image);
        stim_ap.write(req);
        @(negedge vif.clk) vif.rst_n <= 1'b1;
        fork
          wait (vif.halted === 1'b1);
          repeat (200000) @(posedge vif.clk);
        join_any
        disable fork;
        repeat (2) @(posedge vif.clk);              // let the monitor report
        seq_item_port.item_done();
      end
    endtask
  endclass

  // ---------------- monitor ----------------
  class cpu8_monitor extends uvm_monitor;
    `uvm_component_utils(cpu8_monitor)
    virtual cpu8_if vif;
    uvm_analysis_port #(cpu8_result) res_ap;
    function new(string name, uvm_component parent); super.new(name, parent); res_ap = new("res_ap", this); endfunction
    function void build_phase(uvm_phase phase);
      if (!uvm_config_db#(virtual cpu8_if)::get(this, "", "vif", vif)) `uvm_fatal("VIF", "no vif")
    endfunction
    task run_phase(uvm_phase phase);
      cpu8_result r;
      int cycles;
      forever begin
        @(posedge vif.clk iff vif.rst_n === 1'b1);
        r = cpu8_result::type_id::create("r");
        cycles = 0;
        while (vif.halted !== 1'b1 && vif.rst_n === 1'b1 && cycles < 200000) begin
          if (vif.out_valid === 1'b1) r.outs.push_back(vif.out_data);
          @(posedge vif.clk); cycles++;
        end
        if (vif.out_valid === 1'b1) r.outs.push_back(vif.out_data);
        r.carry = vif.carry; r.illegal = vif.illegal; r.timeout = (cycles >= 200000);
        res_ap.write(r);
        wait (vif.rst_n === 1'b0);
      end
    endtask
  endclass

  // ---------------- scoreboard ----------------
  `uvm_analysis_imp_decl(_stim)
  `uvm_analysis_imp_decl(_res)
  class cpu8_scoreboard extends uvm_component;
    `uvm_component_utils(cpu8_scoreboard)
    uvm_analysis_imp_stim #(cpu8_item, cpu8_scoreboard)   stim_imp;
    uvm_analysis_imp_res  #(cpu8_result, cpu8_scoreboard) res_imp;
    uvm_analysis_port #(cpu8_iss) model_ap;      // executed trace, for coverage
    cpu8_iss expq[$];
    int unsigned checked, failed;
    function new(string name, uvm_component parent);
      super.new(name, parent);
      stim_imp = new("stim_imp", this); res_imp = new("res_imp", this); model_ap = new("model_ap", this);
    endfunction
    function void write_stim(cpu8_item it);
      cpu8_iss m = new();
      m.load(it.prog.image);
      m.run();
      expq.push_back(m);
      model_ap.write(m);
    endfunction
    function void write_res(cpu8_result r);
      cpu8_iss m;
      if (expq.size() == 0) begin `uvm_error("SB", "result with no stimulus") return; end
      m = expq.pop_front();
      checked++;
      if (r.timeout || r.outs != m.outs || r.carry != m.carry || r.illegal != m.illegal) begin
        failed++;
        `uvm_error("SB", $sformatf("mismatch: dut outs=%p carry=%0b illegal=%0b timeout=%0b | model outs=%p carry=%0b illegal=%0b",
                                   r.outs, r.carry, r.illegal, r.timeout, m.outs, m.carry, m.illegal))
      end
    endfunction
    function void report_phase(uvm_phase phase);
      `uvm_info("SB", $sformatf("programs checked: %0d, mismatches: %0d", checked, failed), UVM_NONE)
    endfunction
  endclass

  // ---------------- functional coverage ----------------
  class cpu8_coverage extends uvm_subscriber #(cpu8_iss);
    `uvm_component_utils(cpu8_coverage)
    bit [7:0] op, prev_op;
    bit       carry, taken;
    covergroup cg_op;
      cp_op:   coverpoint op { bins ops[] = {[0:9]}; }
      cp_pair: coverpoint {prev_op[3:0], op[3:0]} { bins after_add_out = {8'h58}; bins dec_jnz = {8'h67}; bins add_add = {8'h55}; }
    endgroup
    bit [7:0] opa, opb;
    covergroup cg_add;                                 // operand corners of ADD
      cp_a: coverpoint opa { bins zero = {0}; bins max = {8'hFF}; bins mid = {[1:8'hFE]}; }
      cp_b: coverpoint opb { bins zero = {0}; bins max = {8'hFF}; bins mid = {[1:8'hFE]}; }
      x_ab: cross cp_a, cp_b;
    endgroup
    covergroup cg_flags;
      cp_carry: coverpoint carry;
      cp_jnz:   coverpoint taken;
    endgroup
    function new(string name, uvm_component parent); super.new(name, parent); cg_op = new(); cg_add = new(); cg_flags = new(); endfunction
    function void write(cpu8_iss t);
      prev_op = 8'hFF;
      foreach (t.trace[i]) begin op = t.trace[i]; cg_op.sample(); prev_op = op; end
      foreach (t.add_a[i]) begin opa = t.add_a[i]; opb = t.add_b[i]; cg_add.sample(); end
      carry = t.carry; taken = 0; cg_flags.sample();
      foreach (t.jnz_taken[i]) begin taken = t.jnz_taken[i]; carry = t.carry; cg_flags.sample(); end
    endfunction
  endclass

  // ---------------- env and test ----------------
  class cpu8_env extends uvm_env;
    `uvm_component_utils(cpu8_env)
    uvm_sequencer #(cpu8_item) sqr;
    cpu8_driver drv; cpu8_monitor mon; cpu8_scoreboard sb; cpu8_coverage cov;
    function new(string name, uvm_component parent); super.new(name, parent); endfunction
    function void build_phase(uvm_phase phase);
      sqr = uvm_sequencer#(cpu8_item)::type_id::create("sqr", this);
      drv = cpu8_driver::type_id::create("drv", this);
      mon = cpu8_monitor::type_id::create("mon", this);
      sb  = cpu8_scoreboard::type_id::create("sb", this);
      cov = cpu8_coverage::type_id::create("cov", this);
    endfunction
    function void connect_phase(uvm_phase phase);
      drv.seq_item_port.connect(sqr.seq_item_export);
      drv.stim_ap.connect(sb.stim_imp);
      mon.res_ap.connect(sb.res_imp);
      sb.model_ap.connect(cov.analysis_export);
    endfunction
  endclass

  class cpu8_rand_test extends uvm_test;
    `uvm_component_utils(cpu8_rand_test)
    cpu8_env env;
    function new(string name, uvm_component parent); super.new(name, parent); endfunction
    function void build_phase(uvm_phase phase); env = cpu8_env::type_id::create("env", this); endfunction
    task run_phase(uvm_phase phase);
      cpu8_rand_seq seq = cpu8_rand_seq::type_id::create("seq");
      void'($value$plusargs("COUNT=%d", seq.count));
      phase.raise_objection(this);
      seq.start(env.sqr);
      phase.drop_objection(this);
    endtask
    function void report_phase(uvm_phase phase);
      if (env.sb.failed == 0 && env.sb.checked > 0) `uvm_info("TEST", "** CPU8 UVM TEST PASSED **", UVM_NONE)
      else `uvm_error("TEST", "** CPU8 UVM TEST FAILED **")
    endfunction
  endclass
endpackage
