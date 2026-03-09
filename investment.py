"""
Program: investment.py
Vincent Garden 2/18/2026
Chapter 3 Case Study

Application that provides an investment report. User provides the details about the investment. Ouput is calculations for each year individually and some final summaries.
"""

# Input phase
startBalance = float(input("Please, enter the invesment amount >> "))
years = int(input("Next, enter the number of years for the invesment >> "))
rate = float(input("Finally, enter the interest rate as a % >> "))

# Processing phase
rate = rate / 100

# Initialize the accumulator variable for the interest
totalInterest  = 0.0

# Display the header for the table in tabular format
print()
print("%4s%18s%10s%16s" % ("Year", "Starting Balance", "Interest", "Ending Balance" ))

# Compute and display the results for each year using a FOR LOOP
for year in range(1, years + 1):
	interest = startBalance * rate
	endBalance = startBalance + interest
	print("%4d%18.2f%10.2f%16.2f" % (year, startBalance, interest, endBalance))
	startBalance = endBalance
	totalInterest += interest
	# End of loop

# Output phase displaying the totals
print("-" * 50)
print("Final Balance: $%0.2f" % endBalance)
print("Total Interest Earned: $%0.2f" % totalInterest)

input("\nPress ENTER to quit...")