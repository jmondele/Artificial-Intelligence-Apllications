from functions import get_principal, get_rate, get_years, calculate_report


def main():
    print("Developer: Jose Mon,IT")
    print("Annual Compound Interest Investment Report.\n")
    print("Program Requirements:")
    print("1. Write a program that prints a yearly compound interest report table.")
    print("2. Must perform data validation.")
    print("3. Extra credit (10 pts): Use monthly compound interest formula.\n")

    principal = get_principal()
    rate = get_rate()
    years = get_years()

    report, final_amount, total_interest = calculate_report(principal, rate, years)

    print("\nYear\tStarting\tInterest\tEnding")
    for row in report:
        print(f"{row['year']}\t${row['start']:.2f}\t\t${row['interest']:.2f}\t\t${row['end']:.2f}")

    print(f"\nEnding principal: ${final_amount:,.2f}")
    print(f"Total interest earned: ${total_interest:,.2f}")

if __name__ == "__main__":
    main()
