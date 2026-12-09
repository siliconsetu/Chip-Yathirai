# CPU role-play pack: review notes

The source is 4 PDFs: Overview, Role Cards, Command Cards and the Fibonacci program, dated November 2023, with no author or licence shown. I reviewed them as the base for the FE 8-bit CPU case study.

## Verdict
The pack is a good base. It gives a clear 8-bit von Neumann machine with 9 instructions, 4 registers (A, B, C, D), a PC, an address register, a command register, three buses and 256 bytes of memory. I hand-checked the Fibonacci program and it is correct: with 3 iterations it outputs 5. The reference RTL matches it for 0 to 14 iterations.

## Errors found (fixed in our version)
| Where | Problem | Fix |
|---|---|---|
| Command cards, opcode 02 | Written as `000000002`, with one digit too many | `00000010` |
| Command cards, opcode 03 | Steps are numbered 9 to 15 instead of 1 to 7 | Renumbered |
| Command cards, OUT | Step 4 says "Wait the value…" | "Write the value…" |
| Program, address 6 | The binary column shows `0000 0005`, which is not binary | `0000 0101` |
| Program | There is no HALT, so after OUT at address 16 the CPU runs into empty memory | HALT added as opcode 09 at address 18 |
| Role cards | DEC D is done by the ALU, but the DEC card never mentions the ALU | The ALU is named on the card |

## Behaviours to teach (not bugs, but good test-plan items)
1. **Iterations = 0** loops 256 times, because DEC runs before the zero test and 0 − 1 wraps to 255. This is a classic corner case for the verification lab.
2. **8-bit overflow:** 12 iterations give 121 instead of 377. There is no carry flag in the original, so our RTL adds a `carry` output.
3. **Illegal opcodes** are not defined in the pack. Our RTL halts and raises `illegal`.
4. **Variable instruction length:** commands are 1 or 2 bytes, which makes a good decode exercise.

## Use in the programme
* **Electronic role-play:** this is the hub activity `FE-RP1`. Seven roles read their cards on a phone, and the command table and program are on the cards, so nothing is printed. The card text is rewritten in our own words.
* **Original PDFs:** cleared for use by Mano on 8 Dec 2026. They are in `cpu8/docs/roleplay_original/`. Note the errors listed above if you hand them out.
