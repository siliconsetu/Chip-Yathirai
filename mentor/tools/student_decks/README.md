# Student deck builder

Makes the `_Student` anchor decks from the presenter decks in `mentor/*/decks/`: removes speaker notes, staff
"Run by" and "Support" lines, answer-key boxes and mentor paths, and rewrites every lab and demo slide from `content.py`
(GUIDE, FILES, STEPS, DONE). Needs `pip install python-pptx`. From the repo root:

```bash
B=mentor/tools/student_decks/make_student.py
python3 $B CY  mentor/cy/decks/Anchor_CY_Chip_Yathirai.pptx          cy/decks/Anchor_CY_Chip_Yathirai_Student.pptx
python3 $B CYV mentor/cy/decks/Anchor_CY_Verification_Doorbell.pptx  cy/decks/Anchor_CY_Verification_Doorbell_Student.pptx
python3 $B FE  mentor/fe/decks/Anchor_FE_Chip_Yathirai.pptx          fe/decks/Anchor_FE_Chip_Yathirai_Student.pptx
python3 $B PD  mentor/pd/decks/Anchor_PD_Chip_Yathirai.pptx          pd/decks/Anchor_PD_Chip_Yathirai_Student.pptx
```
`content.py` is keyed by presenter slide number: if you add or remove presenter slides, update the keys.
