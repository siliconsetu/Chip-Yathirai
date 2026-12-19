// =============================================================
// Chip Yathirai - sleep_fsm_buggy  (PITFALL HUNT, do not ship)
// Five classic FSM coding mistakes are hidden in this file.
// Find each one, say what hardware it builds, then fix it.
// Check yourself:  yosys -p "read_verilog sleep_fsm_buggy.v; proc; opt" | grep -i latch
// The answer key is in the mentor notes.
// =============================================================

module sleep_fsm_buggy #(
    parameter IDLE_BITS = 24
) (
    input  wire clk,
    input  wire rst_n,
    input  wire activity,
    output wire sleep_out
);

    reg                  state, next_state;
    reg  [IDLE_BITS-1:0] idle_cnt;
    wire                 idle_done = (idle_cnt == {IDLE_BITS{1'b1}});

    // Part 1: state register
    always @(posedge clk) begin
        state = next_state;
    end

    // Part 2: next-state logic
    always @(state or activity) begin
        case (state)
            1'b0: if (!activity && idle_done) next_state = 1'b1;
            1'b1: if (activity)               next_state = 1'b0;
        endcase
    end

    assign sleep_out = state;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)          idle_cnt <= 0;
        else if (activity)   idle_cnt <= 0;
        else if (!idle_done) idle_cnt <= idle_cnt + 1'b1;
    end

endmodule
