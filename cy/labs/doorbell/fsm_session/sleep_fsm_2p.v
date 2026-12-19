// =============================================================
// Chip Yathirai - sleep_fsm_2p
// RTL coding session: the sleep FSM written in the two-part style
//
//   Part 1  state register   : sequential, always @(posedge clk), <=
//   Part 2  next-state logic : combinational, always @(*), =
//   Output  sleep_out        : Moore output, decoded from state
//   Datapath idle_cnt        : its own small clocked block
//
// Same behaviour as 01_rtl/sleep_fsm.v (one-block style), cycle
// for cycle on sleep_out. tb_sleep_fsm_2p.v checks this.
//
//   AWAKE --(no activity for 2^IDLE_BITS cycles)--> SLEEP
//   SLEEP --(any activity)--------------------------> AWAKE
// =============================================================

module sleep_fsm_2p #(
    parameter IDLE_BITS = 24           // idle period = 2^IDLE_BITS cycles
) (
    input  wire clk,                   // free-running clock, never gated
    input  wire rst_n,                 // active-low asynchronous reset
    input  wire activity,              // one-cycle press pulse
    output wire sleep_out              // 1 = asleep (gate the clock)
);

    // ---------------- state encoding ----------------
    localparam AWAKE = 1'b0;
    localparam SLEEP = 1'b1;

    // ---------------- declarations ------------------
    reg                  state;        // flip-flop (Part 1)
    reg                  next_state;   // plain logic (Part 2)
    reg  [IDLE_BITS-1:0] idle_cnt;     // idle timer
    wire                 idle_done;    // timer at its maximum

    assign idle_done = (idle_cnt == {IDLE_BITS{1'b1}});

    // ---------------- Part 1: state register --------
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            state <= AWAKE;
        else
            state <= next_state;
    end

    // ---------------- Part 2: next-state logic ------
    always @(*) begin
        next_state = state;            // default: stay where you are
        case (state)
            AWAKE:   if (!activity && idle_done) next_state = SLEEP;
            SLEEP:   if (activity)               next_state = AWAKE;
            default:                             next_state = AWAKE;
        endcase
    end

    // ---------------- output logic (Moore) ----------
    assign sleep_out = (state == SLEEP);

    // ---------------- datapath: idle counter --------
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            idle_cnt <= {IDLE_BITS{1'b0}};
        else if (activity)
            idle_cnt <= {IDLE_BITS{1'b0}};
        else if (state == AWAKE && !idle_done)
            idle_cnt <= idle_cnt + 1'b1;
    end

endmodule
