# Builds the FE-T1 student RTL (bugs) from the reference RTL. Usage: inject.py SRC DST [bug numbers]
import sys, os, shutil
BUGS = {
 1: ("pc.v", "if (!rst_n)            pc_q <= 8'h00;", "if (!rst_n)            pc_q <= 8'h01;"),
 2: ("decode.v", "8'h09:        is_halt    = 1'b1;", "8'h90:        is_halt    = 1'b1;"),
 3: ("decode.v", "one_byte = 1'b0; is_halt = 1'b0; is_illegal = 1'b0; is_store = 1'b0; is_jnz = 1'b0;", "one_byte = 1'b0; is_halt = 1'b0; is_store = 1'b0; is_jnz = 1'b0;"),
 33:("decode.v", "            default:      is_illegal = 1'b1;\n", ""),
 4: ("cpu8_core.v", "default: begin out_data <= mem_rdata;", "default: begin out_data <= ar;"),
 5: ("cpu8_core.v", "mem_wdata = (ir == OP_STA) ? a : c;", "mem_wdata = (ir == OP_STA) ? c : a;"),
 6: ("alu.v", "assign {cout, sum} = {1'b0, a} + {1'b0, b};", "assign sum  = a + b;\n    assign cout = 1'b0;"),
 7: ("pc.v", "wire take = (d != 8'd0);", "wire take = (d == 8'd0);"),
 8: ("alu.v", "assign dec_out = d - 8'd1;", "assign dec_out = d + 8'd1;"),
}
src, dst = sys.argv[1], sys.argv[2]
which = [int(x) for x in sys.argv[3:]] if len(sys.argv) > 3 else list(range(1, 9))
if 3 in which: which.append(33)
os.makedirs(dst, exist_ok=True)
for f in os.listdir(src): shutil.copy(os.path.join(src, f), dst)
for k in which:
    f, old, new = BUGS[k]; p = os.path.join(dst, f); s = open(p).read()
    assert s.count(old) == 1, (k, f); open(p, "w").write(s.replace(old, new))
