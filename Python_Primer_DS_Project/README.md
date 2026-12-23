# Python Primer Project (P1.29–P1.36)

**Language:** Python 3  
**External libraries:** None

## Project overview
This project implements all eight exercises shown on page 54 of the supplied Python Primer image.

| Exercise | Program |
|---|---|
| P1.29 | Prints all 720 permutations of `c, a, t, d, o, g` |
| P1.30 | Counts divisions by 2 until the value is less than 2 |
| P1.31 | Calculates change using dollar bills and cent coins |
| P1.32 | Console calculator accepting one input per line |
| P1.33 | Button-based calculator with clear and arithmetic operations |
| P1.34 | Prints the sentence 100 times, with eight typo variations |
| P1.35 | Runs birthday-paradox experiments for group sizes 5–100 |
| P1.36 | Counts the frequency of each word |

## How to run
1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python main.py
```

5. Enter a number from 1 to 8 to run an exercise. Enter `0` to exit.

## Notes
- P1.31 uses US-style denominations: $100, $50, $20, $10, $5, $1, and 25¢, 10¢, 5¢, 1¢. The greedy method returns a small number of items for this denomination set.
- P1.35 uses random birthdays and therefore produces slightly different experimental probabilities on each run. Use 1000 or more trials for a steadier estimate.
- P1.36 converts words to lowercase before counting, so `Python` and `python` are counted together. Punctuation is retained as part of a word.

## Repository structure
- `main.py` — all eight Python exercise solutions
- `Project_Report.docx` — project report
- `README.md` — setup and usage instructions
