# Pseudo code:
# import the math module
# display:
#     "investment - to calculate interest earned on an investment"
#     "bond - to calculate monthly home loan repayment"
# request the user to enter either "investment" or "bond" and store in user_choice
# convert user_choice to lowercase

# if user_choice is equal to "investment"
#     request the deposit amount and store in variable P
#     request the interest rate and store in variable rate
#     request the number of years and store in variable t
#     set variable r equal to rate divided by 100
#     request the interest type ("simple" or "compound") and store in variable interest
#     convert interest to lowercase
#
#     if interest is equal to "simple"
#         set variable A equal to P times (1 + r times t)
#         print A
#     else if interest is equal to "compound"
#         set A equal to P times (1 + r) to the power of t
#         print A
#     else
#         print "Error: enter 'simple' or 'compound'"
#
# else if user_choice is equal to "bond"
#     request the present value of the house and store in variable P
#     request the annual interest rate and store in variable rate
#     request the number of months and store in variable n
#     set variable i equal to (rate divided by 100) divided by 12
#     set repayment equal to (i times P) divided by (1 - (1 + i) to the power of -n)
#     print repayment
# else
#     print "Error: invalid selection. Enter 'investment' or 'bond'"
import math

# Display the menu and read the user's user_choice.
# .lower() makes the selection case-insensitive, so "Bond", "BOND" and "bond" are all treated the same way.
print("==================================================================================")
print("""investment - to calculate the amount of interest you'll earn on your investment.
bond       - to calculate the amount you'll have to pay on a home loan.""")

print("==================================================================================")
user_choice = input('Enter either "investment" or "bond" from the menu above to proceed: ').lower()

if user_choice == "investment":
    # Gather the investment inputs from the user and convert to float.
    #"r" is the interest rate entered divided by 100, e.g., if 8% is entered, then “r” is 0.08.
    #"P" is the amount that the user deposits.
    #"t" is the number of years that the money is being invested.
    #"A" is the total amount once the interest has been applied.
 
    P = float(input("Enter the amount you are depositing: "))
    rate = float(input("Enter the interest rate (as a number, e.g. 8 for 8%): "))
    t = float(input("Enter the number of years you plan to invest: "))

    # Convert the percentage to a decimal, e.g. 8 -> 0.08
    r = rate / 100

    # Ask for the interest type and make it case-insensitive too.
    interest = input('Do you want "simple" or "compound" interest? ').lower()

    if interest == "simple":
        A = P * (1 + r * t)
        print(f"Using simple interest, you will have R{A:.2f} after {t:.0f} years.")
    elif interest == "compound":
        A = P * math.pow((1 + r), t)
        print(f"Using compound interest, you will have R{A:.2f} after {t:.0f} years.")
    else:
        print("Invalid interest type. Please enter either 'simple' or 'compound'.")

elif user_choice == "bond":
    # Get the bond inputs.
    # "P" is the present value of the house.
    # "i" is the monthly interest rate, calculated by dividing the annual interest rate by 12
    # "n" is the number of months over which the bond will be repaid.

    P = float(input("Enter the present value of the house: "))
    rate = float(input("Enter the annual interest rate (as a number, e.g. 9 for 9%): "))
    n = float(input("Enter the number of months to repay the bond: "))

    # Monthly interest rate: divide the annual rate by 100, then by 12.
    i = (rate / 100) / 12

    # Monthly repayment formula.
    repayment = (i * P) / (1 - (1 + i) ** (-n))
    print(f"You will have to repay R{repayment:.2f} each month.")

else:
    # if there is any other input that is not "investment" or "bond".
    print("Invalid selection. Please type 'investment' or 'bond'.")