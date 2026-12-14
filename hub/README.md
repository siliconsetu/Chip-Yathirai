# Chip Yathirai activity hub

An offline quiz and game server for one hall, with no printables. It runs on one mentor laptop. Students join over the hall's local wifi, or over the laptop's own hotspot, from a phone or a laptop. No internet is needed, and nothing has to be installed beyond Python 3.8 or later.

## Run it in a hall

1. Turn on the laptop hotspot, or join the hall's local wifi. Students join the same network, so stay close: the range is about 15 m.
2. Start the hub with your hall's activities:
   ```
   python3 hub.py --only FE --pin 4321           # Hall-FE
   python3 hub.py --only PD --pin 4321           # Hall-PD
   python3 hub.py --only CY,JOINT --pin 4321     # Hall-CY and the joint close
   ```
3. The hub prints three addresses:
   * **Students:** `http://<ip>:8080/`. Share it from the anchor-deck slide, or show it as a QR code.
   * **Facilitator:** `http://<ip>:8080/host`. Use it on the volunteer's own screen and never project it. It opens and closes activities, moves the quiz-off forward, shows or hides scores on the board, adjusts points, and downloads a CSV of the scores.
   * **Questions:** `/qboard` on the board laptop and `/qhost` for the facilitator. See *Expectations and questions* below.
   * **Big screen:** `http://<ip>:8080/board`. Project this one. It shows the student join address in large type with a QR code, the live scoreboard and the current quiz-off question, and never shows answers. If you open it as localhost, it picks the hotspot or LAN address automatically (Windows hotspot is 192.168.137.1). Opening it with the laptop IP shows exactly that address.
4. Results are saved to `results/<id>.json` after every submission, so a crash or restart loses nothing.

### Scoring
* **Volunteer:** `http://<ip>:8080/scores` (PIN). It shows a team-by-activity table with totals and rank. Type a number and press Enter to override a cell, and use clear to undo. You can also merge a mistyped team name into the right one and download the standings as CSV. Overrides and point adjustments are saved in `results/_scoring.json`, so they survive a restart.
* **Teams:** once students join with a team name, a bar at the top of their screen shows the team's total and its rank (rank R of N). It refreshes every 5 seconds.
* **Board:** "Overall standings" lists every team, ranked 1 to N (ties share a rank), above the per-activity scoreboards.
* **How totals are built:** team activities add up their points. For an individual quiz, the team gets the average of its members' scores, so bigger teams don't gain an edge. Clock-tree points come from the rank ladder `rank_points` (default 10, 8, 6, 5, 4, 3, 2, 1). An activity counts in the public standings once its scores are shown on the board or it is closed. Quiz-off and hunt always count. Set `"counts_in_total": false` in an activity file to leave it out.

Check your content files before the day with `python3 hub.py --check`.

On Windows, allow Python through the firewall when it asks, choosing private networks.

## Run it on a server behind nginx

See `deploy/INSTALL.md` in the VPS package. In short: `python3 hub.py --bind 127.0.0.1 --port 8090 --behind-proxy --public-url https://mepco.intranet.siliconsetu.in/`, with the PIN in the `HUB_PIN` environment variable. `--public-url` makes the board QR codes point at the public address.

## Expectations and questions (always on)

This module is not an activity and needs no content file. It is on whenever the hub runs, in every hall.

* **Students** open their usual address and use the **Expectations and questions** card under the activity list, or go straight to `http://<ip>:8080/ask`. They choose *A question* or *An expectation*, type, and send. They can hide their name on the screen (the facilitator still sees it). Their own sent items and whether each has been answered show under the form.
* **Board laptop:** project `http://<ip>:8080/qboard`. Each new entry appears as a new row within two seconds, newest at the top, with a QR code for `/ask`. Answered rows are dimmed and pinned rows stay on top. Options: `/qboard?order=old` (oldest first), `/qboard?only=session` (only the current session), `/qboard?kind=question` or `?kind=expectation`.
* **Facilitator:** open `http://<ip>:8080/qhost` with the PIN (also linked from `/host`). From there you can:
  * set the **session label** (for example *Intro: expectations and questions*, *Day 1 S2*). Each new entry is tagged with it, so questions from the intro, concept sessions and labs stay separate;
  * **add a question asked aloud** so oral questions sit on the same board;
  * mark entries **Answered**, **Pin to top**, **Hide from board** (for duplicates or off-topic posts) or **Edit** (fix typos);
  * **Pause** intake, **Download CSV**, or **Clear all** (download the CSV first).

Suggested use for the 10-minute intro: set the label to *Intro: expectations and questions*, project `/qboard`, and let students either speak (the volunteer types it in with *Add a question asked aloud*) or send from their phones. Before each concept session, change the label; the board keeps running.

Everything is saved to `results/_questions.json` after each change, so a restart loses nothing. A device can send one entry every 5 seconds, and a repeat of the same text within a minute is refused.

## Content format: one JSON file per activity in `content/`

**Where the content lives in the repo:** the activity files hold the answer keys, so they are in `mentor/hub/content/` (mentor copy only). `hub.py` uses `content/` next to it if that folder exists (the hub laptop and VPS packages), and otherwise `../mentor/hub/content/`. Paths below that say `content/` mean that folder.

Fields that every activity has:

| Field | Meaning |
|---|---|
| `id` | Activity ID from the timetable, such as `FE-Q1`. It must be unique and is also used as the results file name. |
| `title` | Shown to students. |
| `type` | One of `quiz`, `spot`, `hunt`, `roleplay`, `quizoff`, `clocktree`, `order`. |
| `stream` | `CY`, `FE`, `PD` or `JOINT`. `--only` filters on this field. |
| `hall` | `Hall-CY`, `Hall-FE` or `Hall-PD`. These are placeholder names until the real hall names are known. |
| `instructions` | One or two lines shown at the top. |

**Secret fields never leave the laptop:** `answer`, `token`, `errors`, `rule`, `key`, `notes_for_host`. Answer keys belong only in these fields.

### `quiz`: individual multiple choice, marked automatically
```json
{"questions": [
  {"id": "q1", "text": "…", "options": ["A", "B", "C", "D"], "answer": 1, "marks": 1},
  {"id": "q2", "text": "… (pick all)", "multi": true, "options": ["…"], "answer": [0, 2]},
  {"id": "q3", "text": "Free text answer", "answer": "setup"}],
 "show_score_to_player": true}
```
`answer` is a 0-based option index, a list of indexes when `multi` is true, or a string for free text. Free-text answers are compared ignoring case and leading or trailing spaces. Each student can submit once.

### `spot`: find the errors on a grid or an image (layout puzzle, DRC hunt)
```json
{"points_per_error": 2, "points_per_rule": 1, "penalty_per_wrong": 0, "first_bonus": 1,
 "rule_options": ["min width", "min spacing", "enclosure"], "ask_fix": true,
 "items": [
  {"id": "L1", "title": "Mini layout 1",
   "grid": {"rows": 4, "cols": 6, "legend": {"m": {"name": "metal1", "color": "#6fa8dc"}},
            "cells": [["m", "m", ".", "…"]]},
   "errors": [{"cell": [0, 2], "rule": "min spacing"}],
   "question": {"text": "Which error explains the LVS open?", "options": ["…"], "answer": 2, "points": 2}},
  {"id": "D1", "title": "DRC layout", "image": "drc1.svg",
   "errors": [{"rect": [10, 20, 8, 6], "rule": ["min spacing", "spacing"]}]}]}
```
* Use `grid` for small cell layouts. Errors are `[row, col]`, counted from 0.
* Use `image` for an SVG or PNG in `content/media/`. Errors are `rect: [x, y, w, h]` given as percentages of the image width and height.
* `rule` can be one accepted name or a list of accepted names. Rules are scored only when `points_per_rule` is above 0, and students then type a rule for each mark.
* Fixes typed into `ask_fix` are saved in the results file. The volunteer marks them and uses **Adjust points** to add those marks.
* Each team submits once per item. `first_bonus` goes to the first team with a perfect item.

### `hunt`: clues unlocked by tokens (bug treasure hunt)
```json
{"stages": [{"clue": "Start in alu.v …", "token": "ALPHA-17"}, {"clue": "…", "token": "…"}]}
```
A team sees clue 1, and each correct token unlocks the next clue. Each stage solved is worth 1 point, and ties go to the team that finished earlier. Tokens are compared ignoring case. The token is printed by the passing test in the lab repository.

### `roleplay`: role cards, a checklist, and a panel scoring form
```json
{"roles": [{"name": "Reviewer", "brief": "…"}],
 "checklist": ["…"], "decision": ["Go", "No-go"],
 "rubric": [{"id": "evidence", "name": "Evidence", "max": 5}]}
```
Students read the role cards and the checklist. The panel enters scores per team using the facilitator PIN, and scoring a team again replaces its earlier score. Scores appear on the board only after the facilitator chooses **Show scores**.

### `quizoff`: rounds driven by the facilitator, one answer per team (joint showcase)
```json
{"points": 2,
 "rounds": [{"name": "Round 1: Front End", "multiplier": 1, "questions": [{"text": "…", "options": ["…"], "answer": 1}]},
            {"name": "Round 3: Shared", "multiplier": 2, "fastest_bonus": 1, "questions": ["…"]}]}
```
The facilitator presses **Next question**, and the board and every phone show that question. A correct answer scores `points` × `multiplier`, and the first correct team gets `fastest_bonus` on top. Each stream sends its rounds, and FE merges them into one `JOINT-G2.json`.

### `clocktree`: clock tree balancing game
```json
{"max_per_sink": 10,
 "buffers": [{"id": "small", "name": "Small buffer", "delay_ps": 10}, {"id": "large", "delay_ps": 25}],
 "sinks": [{"id": "S1", "base_ps": 120}]}
```
Teams add buffers to each sink and can resubmit as often as they like. The server computes skew (the maximum latency minus the minimum) and the number of buffers used. The ranking is lowest skew first, then fewest buffers, then the earliest submission.

### `order`: card sort and matching, one entry per team per round (chip-flow card sort)
```json
{"fastest_bonus": 3,
 "rounds": [
  {"id": "r1", "name": "Order the stages", "kind": "order", "points_per_position": 1,
   "cards": ["Spec", "Architecture", "RTL"], "answer": [0, 1, 2]},
  {"id": "r2", "name": "Match in and out", "kind": "match", "points_per_match": 1,
   "left": ["Synthesis"], "right": ["Verilog in, netlist out"], "answer": [0]}]}
```
* For `order` rounds, `answer` lists the indexes into `cards` in the correct sequence.
* For `match` rounds, `answer[i]` is the index into `right` that pairs with `left[i]`.
* The server shuffles the cards and the right-hand items before sending them, so writing them in the correct order in the file gives nothing away.
* `fastest_bonus` goes to the first team with a perfect round.

## Files
* `hub.py`: the server. It uses only the Python standard library.
* `static/`: the student, facilitator and board pages, plus `qboard.html` and `qhost.html` for expectations and questions.
* `content/` (in the repo: `mentor/hub/content/`): activity JSON files. Some are drafts marked DRAFT, and one is an example: `EXAMPLE-clocktree.json.example`.
* `results/`: created on first run. Copy it off the laptop after each day.
