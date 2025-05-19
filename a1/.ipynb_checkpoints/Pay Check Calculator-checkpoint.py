
print("Pay Check Calculator ")
print("Program calculates net pay based upon hours worked, hourly rate, and taxes paid. ")

print(" Developer: Jose Mon, IT ")
print("1. Must use float data type for user input. ")
print("2. Must round calculations two decimal places. ")
print("3. Must format currency with  dollar sign, and two decimal places. ")

print("User Input: " )
hours_worked = float(input("Hours Worked: "))
hourly_rate = float(input("Hourly Rate: $"))
tax_rate_percent = float(input("Tax Rate (percent): "))

# Calculations
gross_pay = hours_worked * hourly_rate
tax_amount = gross_pay * (tax_rate_percent / 100)
net_pay = gross_pay - tax_amount

# Output
print("\nProgram Output:")
print(f"Gross Pay:     ${gross_pay:,.2f}")
print(f"Tax Rate:      {tax_rate_percent:.2f}%")
print(f"Tax Amount:    ${tax_amount:,.2f}")
print(f"Net Pay:       ${net_pay:,.2f}")
