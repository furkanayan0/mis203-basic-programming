## Week 08

What did you change? I reviewed the generated formatting strings to ensure exact column spacing for the menu and receipts, and tested edge cases for invalid file lines and missing menu files.
Tests:
1. Discount boundary test: Ordered 3 x Toast (270.00 TRY) -> 0.00 TRY discount (Total: 270.00 TRY). Ordered 1 x Green Tea (45.00) + 3 x Latte (255.00) = 300.00 TRY subtotal -> 30.00 TRY discount applied (Total: 270.00 TRY).
2. Invalid line in menu.txt: Added `Z99|Juice|drink|10|5` to `data/menu.txt` -> Program printed `Skipped line 7: Z99|Juice|drink|10|5` and loaded the valid 6 items without crashing.
3. Missing menu.txt: Renamed `menu.txt` temporarily -> Program printed `data/menu.txt not found. Create it first.` and exited cleanly without traceback errors.
Why three files? `cafe.py` defines the core data models (`MenuItem` and `Order`) and business rules, `storage.py` handles reading and writing all text files, and `main.py` manages the user interface and menu loop. Separating the program into three files makes the code easier to read, test, and update without breaking unrelated parts.
