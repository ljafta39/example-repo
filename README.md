# Finance Calculator

A command-line Python program that performs two common financial calculations: the interest earned on an investment, and the monthly repayment due on a home loan (bond).

## Description

When the program runs, it displays a menu and asks the user to choose between **investment** and **bond**. Based on the selection, it prompts for the relevant figures and prints the result.

- **Investment** – Calculates the total amount you will have after a given number of years, using either **simple** or **compound** interest. You provide the deposit amount, the annual interest rate, the number of years, and the interest type.

- **Bond** – Calculates the fixed monthly repayment on a home loan. You provide the present value of the house, the annual interest rate, and the number of months over which the loan will be repaid.

The menu selection and the interest type are case-insensitive, so inputs such as `Bond`, `BOND`, and `bond` are all accepted.

## Requirements

- Python 3.x

No external libraries are required. The program uses only the built-in `math` module.

## How to Run

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run the program:

   ```bash
   python finance_calculator.py
   ```


## Example

```
----------------------------------------------------------------------------------
investment - to calculate the amount of interest you'll earn on your investment.
bond       - to calculate the amount you'll have to pay on a home loan.
----------------------------------------------------------------------------------
Enter either "investment" or "bond" from the menu above to proceed: investment
Enter the amount you are depositing: 10000
Enter the interest rate (as a number, e.g. 8 for 8%): 8
Enter the number of years you plan to invest: 5
Do you want "simple" or "compound" interest? compound
Using compound interest, you will have R14693.28 after 5 years.
```

## Formulas Used

- **Simple interest:** `A = P * (1 + r * t)`
- **Compound interest:** `A = P * (1 + r) ** t`
- **Bond repayment:** `repayment = (i * P) / (1 - (1 + i) ** -n)`

Where `P` is the principal/present value, `r` is the annual interest rate as a decimal, `t` is the number of years, `i` is the monthly interest rate, and `n` is the number of months.
