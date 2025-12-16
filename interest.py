import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
while True:
    # Define formatter function
    def currency_formatter(x, pos):
        return '${:,.0f}'.format(x)

    def final_monthly_compound_amount(principal, monthly_contribution, rate, years, n):
        A = principal * ((1 + rate / n) ** (n * years)) + monthly_contribution * \
            ((1 + rate / n) ** (n * years) - 1) * (n / rate)
        return A

    def final_annually_compound_amount(principal, monthly_contribution, rate, years):
        total_months = 12 * years
        future_value = principal * (1 + rate) ** years
        for k in range(1, total_months + 1):
            # Each contribution made at end of month k
            months_remaining = total_months - k
            years_remaining = months_remaining / 12
            future_value += monthly_contribution * \
                (1 + rate) ** years_remaining
        return future_value

    print("WELCOME TO THE INTEREST CALCULATOR")

    while True:
        try:
            principal_amount = (input("Enter the principal amount: $")).strip()
            principal_amount = float(principal_amount)
        except ValueError:
            print("Invalid input for principal amount. Please enter a valid number.")
            continue
        else:
            break
    while True:
        try:
            monthly_contribution = (
                input("Enter the monthly contribution: $")).strip()
            monthly_contribution = float(monthly_contribution)
        except ValueError:
            print("Invalid input for monthly contribution. Please enter a valid number.")
            continue
        else:
            break
    while True:
        try:
            interest_rate = (
                input("Enter the annual interest rate (in %): ")).strip().strip('%')
            interest_rate = float(interest_rate) / 100
        except ValueError:
            print("Invalid input for interest rate. Please enter a valid number.")
            continue
        else:
            break
    while True:
        try:
            years = (input("Enter the number of years: ")).strip()
            years = int(years)
        except ValueError:
            print("Invalid input for years. Please enter a valid number.")
            continue
        else:
            break
    while True:
        compound_frequency = (
            input("Enter the compounding frequency (annually,monthly)): ")).strip()
        if compound_frequency not in ["annually", "monthly"]:
            print(
                "Invalid input for compounding frequency. Please enter 'annually' or 'monthly'.")
            continue
        elif compound_frequency == "monthly":
            n = 12
            final_amount = final_monthly_compound_amount(
                principal_amount, monthly_contribution, interest_rate, years, n)
            break
        elif compound_frequency == "annually":
            final_amount = final_annually_compound_amount(
                principal_amount, monthly_contribution, interest_rate, years)
            break

    print("=" * 30)
    print(f"Future Value: ${final_amount:.2f}")
    print("=" * 30)

    print()
    print()
    while True:
        query = input(
            "Do you want to see a graph of the future value? (yes/no): ").strip().lower()
        if query == "yes":
            if compound_frequency == "monthly":
                balance_axis = []
                years_axis = []
                principle_amount_overtime = []
                for i in range(0, years + 1):
                    balance_axis.append(final_monthly_compound_amount(
                        principal_amount, monthly_contribution, interest_rate, i, n))
                    years_axis.append(2025 + i)
                    principle_amount_overtime.append(
                        principal_amount + (monthly_contribution * 12 * i))
                plt.plot(years_axis, balance_axis,
                         label='principal + contributions + interest earned')
                plt.plot(years_axis, principle_amount_overtime, linestyle='--',
                         color='orange', label='Principal + Contributions')
                plt.title("Future Value Over Time (Monthly Compounding)")
                plt.xlabel("Years")
                plt.ylabel("Future Value ($)")
                plt.gca().yaxis.set_major_formatter(
                    FuncFormatter(currency_formatter))  # Format y-axis
                plt.grid(True)
                plt.tight_layout()
                plt.legend()
                plt.show()

            elif compound_frequency == "annually":
                balance_axis = []
                years_axis = []
                principle_amount_overtime = []
                for i in range(0, years + 1):
                    balance_axis.append(final_annually_compound_amount(
                        principal_amount, monthly_contribution, interest_rate, i))
                    years_axis.append(2025 + i)
                    principle_amount_overtime.append(
                        principal_amount + (monthly_contribution * 12 * i))
                plt.plot(years_axis, balance_axis,
                         label='principal + contributions + interest earned')
                plt.plot(years_axis, principle_amount_overtime, linestyle='--',
                         color='orange', label='Principal + Contributions')
                plt.title("Future Value Over Time (Annual Compounding)")
                plt.xlabel("Years")
                plt.ylabel("Future Value ($)")
                plt.gca().yaxis.set_major_formatter(
                    FuncFormatter(currency_formatter))  # Format y-axis
                plt.grid(True)
                plt.tight_layout()
                plt.legend()
                plt.show()
            break
        elif query == "no":
            print("Thank you for using the Interest Calculator!")
            break
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")
            continue
