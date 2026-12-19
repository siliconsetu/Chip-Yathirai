// =============================================================
// Chip Yathirai - CY verification session
// TB4: ALL-IN-ONE testbench for the doorbell (doorbell_top)
//
//   directed tests   (test_directed.vh)
// + random tests     (test_random.vh)
// + file input       (test_file_input.vh, reads stimulus.txt)
// + FILE OUTPUT      every check -> results.csv, coverage -> coverage.txt
// + COVERAGE         a passive monitor counts which scenarios
//                    really happened (functional coverage bins)
//
// Run: sh run_verif.sh 4      (+seed=N +n=N +stim=file work here too;
//      +no_directed +no_random +no_file skip a phase)
// =============================================================
`timescale 1ns/1ps
module tb4_all;
`include "tb_doorbell_common.vh"
`include "test_directed.vh"
`include "test_random.vh"
`include "test_file_input.vh"

    // ---------------- Coverage monitor -----------------------
    // It only WATCHES the pins; it never drives anything.
    // Plain Verilog has no covergroup, so each bin is a counter.
    localparam NBINS = 18;
    integer cov [0:NBINS-1];
    reg [8*28-1:0] cov_name [0:NBINS-1];
    //  0..9  : each digit 0-9 shown on the display      (FR2, FR3)
    //  10    : wrap 9 -> 0 without a reset              (FR2)
    //  11    : LED blink                                (FR4)
    //  12    : entered SLEEP                            (FR5, FR7)
    //  13    : woke from SLEEP by a press               (FR6)
    //  14    : reset while count was not 0              (reset)
    //  15    : glitch on btn_in (< 8 clocks)            (FR1)
    //  16    : normal press (8..29 clocks)              (FR1)
    //  17    : long press (30 clocks or more)           (FR1)

    integer d, prev_d = -1, k, cfile, width;
    time    t_rise;

    initial begin
        for (k = 0; k < NBINS; k = k + 1) cov[k] = 0;
        for (k = 0; k < 10;    k = k + 1) cov_name[k] = {"digit ", 8'h30 + k[7:0], " shown"};
        cov_name[10] = "wrap 9 to 0";        cov_name[11] = "LED blink";
        cov_name[12] = "enter SLEEP";        cov_name[13] = "wake from SLEEP";
        cov_name[14] = "reset mid-count";    cov_name[15] = "glitch (<8 clk)";
        cov_name[16] = "normal press";       cov_name[17] = "long press (>=30 clk)";
    end

    // Sample on the clock edge (like a covergroup @(posedge clk)):
    // the display is stable there, so in-between glitches are not counted.
    always @(posedge clk) begin                   // display bins
        d = digit_of(seg_out);
        if (d >= 0 && d != prev_d) begin
            cov[d] = cov[d] + 1;
            if (rst_n && prev_d == 9 && d == 0) cov[10] = cov[10] + 1;
            prev_d = d;
        end
    end
    always @(posedge led_blink) cov[11] = cov[11] + 1;
    always @(posedge sleep_led) cov[12] = cov[12] + 1;
    always @(negedge sleep_led) if (rst_n) cov[13] = cov[13] + 1;
    always @(negedge rst_n)     if (digit_of(seg_out) > 0) cov[14] = cov[14] + 1;
    always @(posedge btn_in)    t_rise = $time;
    always @(negedge btn_in) begin                 // input bins: pulse width
        width = ($time - t_rise) / 10;             // in clocks
        if      (width < 8)  cov[15] = cov[15] + 1;
        else if (width < 30) cov[16] = cov[16] + 1;
        else                 cov[17] = cov[17] + 1;
    end

    task cov_summary(input [8*24-1:0] after);     // one line per phase
        integer hit;
        begin
            hit = 0;
            for (k = 0; k < NBINS; k = k + 1) if (cov[k] > 0) hit = hit + 1;
            $display("   coverage after %0s: %0d/%0d bins (%0d%%)", after, hit, NBINS, hit * 100 / NBINS);
            for (k = 0; k < NBINS; k = k + 1)
                if (cov[k] == 0) $display("      hole: bin %0d %0s", k, cov_name[k]);
        end
    endtask

    task cov_report(input integer f);              // f = 1 screen, else a file
        integer hit;
        begin
            hit = 0;
            $fdisplay(f, "FUNCTIONAL COVERAGE (doorbell_top)");
            for (k = 0; k < NBINS; k = k + 1) begin
                if (cov[k] > 0) hit = hit + 1;
                $fdisplay(f, "  bin %2d  %-26s hits %5d  %s", k, cov_name[k], cov[k], cov[k] > 0 ? "HIT" : "HOLE");
            end
            $fdisplay(f, "  TOTAL   %0d/%0d bins hit (%0d%%)", hit, NBINS, hit * 100 / NBINS);
        end
    endtask

    // ---------------- Test sequence --------------------------
    initial begin
        $dumpfile("tb4_all.vcd");
        $dumpvars(0, tb4_all);

        logf = $fopen("results.csv", "w");         // FILE OUTPUT
        $fdisplay(logf, "time_ns,result,check,expected,got");

        // Skip a phase to see what the others miss:  +no_directed  +no_random  +no_file
        do_reset;
        if (!$test$plusargs("no_directed")) begin run_directed;   cov_summary("directed");   end
        if (!$test$plusargs("no_random"))   begin run_random;     cov_summary("random");     end
        if (!$test$plusargs("no_file"))     begin run_file_input; cov_summary("file input"); end

        $fdisplay(logf, "# %0d checks, %0d failed", checks, errors);
        $fclose(logf);

        cov_report(1);                             // screen
        cfile = $fopen("coverage.txt", "w");       // FILE OUTPUT
        cov_report(cfile);
        $fclose(cfile);
        $display("Wrote results.csv (every check) and coverage.txt");

        report;
        $finish;
    end
endmodule
