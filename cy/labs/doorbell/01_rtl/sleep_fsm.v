// =============================================================
// Chip Yatra - sleep_fsm
// Session 6 (Low Power Design): FSM-based clock gating control
//
// Concept:
//   This is our chip's first FINITE STATE MACHINE (FSM) - the
//   most "real chip" concept in this design. It has two states:
//
//     AWAKE : normal operation (sleep_out = 0)
//     SLEEP : idle for too long, gate the clock to save power
//             (sleep_out = 1)
//
//   If no 'activity' (button press) occurs for 2^IDLE_BITS
//   cycles, the FSM moves to SLEEP. Any activity wakes it
//   immediately back to AWAKE.
//
//   In Session 6 we extend this design by using sleep_out to
//   gate the clock to the counter/display logic via a clock-gate
//   cell (see docs/low_power_notes.md for the gated-clock variant
//   and why naive clock gating with an AND gate can be risky -
//   it can create glitches; real designs use a "clock gating
//   cell" / integrated clock gate (ICG) which is glitch-free).
// =============================================================

module sleep_fsm #(
    parameter IDLE_BITS = 24
) (
    input  wire clk,
    input  wire rst_n,
    input  wire activity,
    output reg  sleep_out
);

    localparam AWAKE = 1'b0;
    localparam SLEEP = 1'b1;

    reg state;
    reg [IDLE_BITS-1:0] idle_cnt;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state     <= AWAKE;
            idle_cnt  <= {IDLE_BITS{1'b0}};
            sleep_out <= 1'b0;
        end else begin
            case (state)
                AWAKE: begin
                    if (activity) begin
                        idle_cnt <= {IDLE_BITS{1'b0}};
                    end else if (idle_cnt == {IDLE_BITS{1'b1}}) begin
                        state     <= SLEEP;
                        sleep_out <= 1'b1;
                    end else begin
                        idle_cnt <= idle_cnt + 1'b1;
                    end
                end

                SLEEP: begin
                    if (activity) begin
                        state     <= AWAKE;
                        sleep_out <= 1'b0;
                        idle_cnt  <= {IDLE_BITS{1'b0}};
                    end
                    // else: remain in SLEEP, sleep_out stays 1
                end
            endcase
        end
    end

endmodule
