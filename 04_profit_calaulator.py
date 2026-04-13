/* PROJECT NAME: Dynamic profit Analysis tool
BUSINESS GOAL: To automate profit calculations for retail transactions and provide instant alerts for sales performance, helping traders identify profitable sales versus losses in real-time.
DATE: April 2026
*/

-- THE CODE:
-- # Market Profit Calculator
print("--- Ogbete Market Digital Assistant ---")

# Step 1: Get the data
selling_price = float(input("What did you sell it for? "))
cost_price = float(input("What was your cost price? "))

# Step 2: Do the math
profit = selling_price - cost_price

# Step 3: Show the result simply
print(f"Analysis Complete: Your profit is {profit} NGN.").

-- RESULT OBSERVED:
-- The script successfully accepted user input, converted the string data into floating-point numbers, calculated the difference, and dynamically formatted the output. When tested with a 5000 NGN selling price and 3000 NGN cost price, it accurately returned a 2000.0 NGN profit.