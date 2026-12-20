# Order Approval System

A Python script that evaluates a customer order against basic business rules—such as valid quantities, account status, and credit limit—and displays a formatted approval summary in the terminal.

## Features
* Accepts customer name, item name, quantity, unit price, account status, and credit limit.
* Calculates the total order amount in `TRY` automatically.
* Applies conditional validation rules (`if / elif / else`) to classify orders as `APPROVED`, `REJECTED`, or `MANUAL REVIEW REQUIRED`.
* Displays a clear reason for the decision in a structured summary card using Python f-strings.

## Requirements
* Python 3.6 or higher

## How to Run
1. Save the script as `lab03_order_approval.py`.
2. Open your terminal or command prompt in the folder containing the file.
3. Run the following command:

```bash
python lab03_order_approval.py