# PD Lab 8: Timing follow-up and remaining labs (self-paced)
**Day 4 S3, 45 min, then the 17:00 follow-up hour. Individuals or pairs.** Support: the Day 4 mentor and Ilavenil.

**Goal:** Find the fastest clock your CPU8 core can meet on Sky130 after routing, then finish any lab you missed.

**Start (every lab):** in WSL (Ubuntu), `cd ~/Chip-Yathirai/pd/labs/cpu8_pd/configs`, then `python3 -m librelane --dockerized`. Type the `librelane ...` commands below inside that container shell. Runs land in `configs/runs/<tag>/`. To collect a run's numbers for your tables: `bash ../tools/capture_stages.sh <tag>`.

## Steps
1. **Fmax sweep.** Copy `base.json` to `sweep.json`. Run the full flow at 10, 9, 8, 7 and 6 ns, using tags `p10`, `p9` and so on. Each run takes about 2 minutes on a laptop.
2. **Fill in the table, then plot WNS against period.** The curve may not be smooth: the tools make different choices at each period, so a tighter clock can sometimes give a slightly better slack. Explain any bump you see.

| Period (ns) | Setup WNS | Hold WNS | Area | Power | Route DRC |
|---|---|---|---|---|---|
| 10 | | | | | |
| 9 | | | | | |
| 8 | | | | | |
| 7 | | | | | |
| 6 | | | | | |

3. **Question.** The CPU takes 3 to 6 cycles per instruction. At your best period, how many instructions per second does it run on average for the Fibonacci program?
4. **Push one period.** Take the fastest period that failed by less than 0.3 ns and add the Lab 7 resizer settings. Does it close?
5. **Catch up.** Finish any of Labs 1 to 7 that you didn't complete, and log questions for the online follow-up sessions.

**Exit check:** Lab 8 is started and the final quiz is marked.
