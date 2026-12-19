// =============================================================
// test_random.vh : RANDOM tests
// The testbench picks the inputs (with a seed) and the reference
// model (exp_count) works out the answer. Same seed = same test.
// Run with another seed:  vvp sim.vvp +seed=7 +n=500
// =============================================================
    integer seed = 1, n_iter = 200;

    task run_random;
        integer i, kind, hold, gap, long_gap;
        begin
            if (!$value$plusargs("seed=%d", seed)) seed = 1;
            if (!$value$plusargs("n=%d", n_iter))  n_iter = 200;
            $display("-- Random tests: %0d iterations, seed %0d", n_iter, seed);
            for (i = 0; i < n_iter; i = i + 1) begin
                kind     = {$random(seed)} % 10;           // 0..9
                hold     = 12 + {$random(seed)} % 19;      // 12..30 clocks
                long_gap = ({$random(seed)} % 5) == 0;     // 1 in 5 gaps is long
                gap      = long_gap ? 100 + {$random(seed)} % 51    // 100..150
                                    :  12 + {$random(seed)} % 29;   //  12..40
                if (kind < 2) begin                        // 20%: noise only
                    glitch(1 + {$random(seed)} % 5);       // 1..5 clocks
                    check_count("R glitch ignored");
                end else begin
                    if (kind < 4) bounce_press(hold, gap); // 20%: bouncy press
                    else          press(hold, gap);        // 60%: clean press
                    check_count("R count");
                    check_flag(sleep_led, long_gap, "R sleep after gap");
                end
            end
        end
    endtask
