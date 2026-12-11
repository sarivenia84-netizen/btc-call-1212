You are building a tiny Python program for a crypto prediction competition.

TASK: Write a program `main.py` in the current directory plus an `entry.txt` file.

1. `main.py`: a small Python program that, when run, writes a single sentence to /output/entry.txt (create the directory if needed). The sentence is at most 160 characters, in English, family friendly, ONE sentence that gives an exact BTC/USD closing price for tomorrow and the single macro or on-chain catalyst that gets it there. The sentence must name a real exact price level, a specific catalyst (a scheduled event, data print, flows figure, or technical level), an unambiguous direction, and carry conviction with no hedging. No filler.

2. The program should embed its final call as a constant string, write it to /output/entry.txt, and print it.

3. Keep the program clean and simple (under 30 lines).

Context you must encode in the call: BTC is near $46,765, having been rejected at $50,433 two days ago and closing Friday near $46,757. Tomorrow is Saturday Dec 13 UTC close. Think about which specific catalyst (e.g. weekend liquidity, ETF flow momentum, a technical level like $46k support or the realized price) drives the sharpest call, pick a price close to a plausible drift from $46,765 with clear direction, and phrase it in one crisp sentence under 160 characters.

Write both files with your write_file tool, then run `python3 main.py` to verify it works, and print the exact sentence you chose.
