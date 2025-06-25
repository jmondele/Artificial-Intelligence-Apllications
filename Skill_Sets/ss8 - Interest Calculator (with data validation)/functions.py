def get_principal():
    while True:
        try:
            principal = float(input("Enter principal: "))
            if 1 <= principal <= 1_000_000:
                return principal
            else:
                print("Principal must be between $1 and $1,000,000.")
        except ValueError:
            print("Not a float! Try again.")

def get_rate():
    while True:
        try:
            rate = float(input("Enter rate (%): "))
            if 1 <= rate <= 10:
                return rate / 100
            else:
                print("Rate must be between 1% and 10% (no percent sign!).")
        except ValueError:
            print("Not a float! Try again.")

def get_years():
    while True:
        try:
            years = int(input("Enter years: "))
            if 1 <= years <= 50:
                return years
            else:
                print("Years must be between 1 and 50.")
        except ValueError:
            print("Not an int! Try again.")

def calculate_report(principal, annual_rate, years):
    monthly_rate = annual_rate / 12
    report = []
    total_interest = 0.0
    amount = principal

    for year in range(1, years + 1):
        start = amount
        # Monthly compound interest formula applied monthly for 12 months
        for _ in range(12):
            amount += amount * monthly_rate
        interest = amount - start
        total_interest += interest
        report.append({
            'year': year,
            'start': start,
            'interest': interest,
            'end': amount
        })

    return report, amount, total_interest
