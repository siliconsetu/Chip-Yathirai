// =============================================================
// test_directed.vh : DIRECTED tests (one per testplan row)
// We choose every input by hand and know every answer.
// =============================================================
    task run_directed;
        begin
            $display("-- Directed tests");
            // D1 reset: display 0, LEDs off                         (FR2, FR3)
            check_count("D1 display after reset");
            check_flag(sleep_led, 1'b0, "D1 sleep_led after reset");
            check_flag(led_blink, 1'b0, "D1 led_blink after reset");

            // D2 one clean press: display 1, LED blinks              (FR1, FR4)
            press(12, 12);
            check_count("D2 first press");
            check_flag(blink_seen, 1'b1, "D2 LED blinked");

            // D3 count up to 9                                       (FR2)
            repeat (8) press(12, 12);
            check_count("D3 nine presses");

            // D4 corner case: 10th press wraps to 0                  (FR2)
            press(12, 12);
            check_count("D4 wrap 9 to 0");

            // D5 a 3-clock glitch is not a visitor                   (FR1)
            glitch(3);
            check_count("D5 glitch ignored");

            // D6 a bouncing press counts exactly once                (FR1)
            bounce_press(12, 12);
            check_count("D6 bounce counts once");

            // D7 holding the button long counts once                 (FR1)
            press(40, 12);
            check_count("D7 long hold counts once");

            // D8 short idle: still awake; long idle: SLEEP           (FR5, FR7)
            press(12, 12);                     // the idle timer restarts here
            idle(30);
            check_flag(sleep_led, 1'b0, "D8 awake after short idle");
            idle(50);
            check_flag(sleep_led, 1'b1, "D8 asleep after long idle");

            // D9 a press wakes the chip and still counts             (FR6)
            press(12, 12);
            check_flag(sleep_led, 1'b0, "D9 press wakes from sleep");
            check_count("D9 count after wake");

            // D10 reset in the middle of counting                    (FR2)
            press(12, 12);
            do_reset;
            check_count("D10 reset mid-count");
        end
    endtask
