// =============================================================
// test_file_input.vh : FILE INPUT tests
// Stimulus AND expected answers come from a text file, one
// command per line. Anyone can add a test without touching
// Verilog. Default file: stimulus.txt  (or +stim=myfile.txt)
// =============================================================
    task run_file_input;
        integer   fin, c, r, ncyc, exp_d, exp_s, lineno;
        reg [8*256-1:0] skip;
        reg [8*64-1:0]  stim_name;
        reg [8*8-1:0]   op;
        begin
            if (!$value$plusargs("stim=%s", stim_name)) stim_name = "stimulus.txt";
            fin = $fopen(stim_name, "r");
            if (fin == 0) begin
                $display("  FAIL cannot open %0s", stim_name);
                errors = errors + 1;
            end else begin
                $display("-- File input tests from %0s", stim_name);
                lineno = 0;
                c = $fgetc(fin);                          // peek at the first character
                while (c != -1) begin                     // -1 = end of file
                    lineno = lineno + 1;
                    if (c == "#" || c == "\n" || c == "\r" || c == " ") begin
                        if (c != "\n") r = $fgets(skip, fin);   // comment or blank: skip line
                    end else begin
                        r = $ungetc(c, fin);              // put it back, then read 4 fields
                        r = $fscanf(fin, "%s %d %d %d", op, ncyc, exp_d, exp_s);
                        if (r == 4) begin
                            case (op)
                                "P": press(ncyc, 12);
                                "B": bounce_press(ncyc, 12);
                                "G": glitch(ncyc);
                                "I": idle(ncyc);
                                "R": do_reset;
                                default: $display("  line %0d: unknown op %0s", lineno, op);
                            endcase
                            check_digit(exp_d, "F display (from file)");
                            if (exp_s != 9)                // 9 = do not check sleep_led
                                check_flag(sleep_led, exp_s[0], "F sleep_led (from file)");
                        end else
                            $display("  line %0d: skipped, needs 4 fields", lineno);
                        r = $fgets(skip, fin);            // rest of the line
                    end
                    c = $fgetc(fin);
                end
                $fclose(fin);
            end
        end
    endtask
