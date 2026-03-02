import sqlite3

# ---------------- DATABASE ---------------- #

conn = sqlite3.connect("emi_history.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS emi_records(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    loan REAL,
    rate REAL,
    years INTEGER,
    emi REAL,
    total_payment REAL
)
""")
conn.commit()


# ---------------- EMI CLASS ---------------- #

class EMICalculator:

    def __init__(self, principal, rate, years):
        self.principal = principal
        self.rate = rate
        self.years = years

        self.monthly_rate = rate / (12 * 100)
        self.months = years * 12

    def calculate_emi(self):

        r = self.monthly_rate
        n = self.months
        p = self.principal

        emi = (p * r * (1 + r) ** n) / ((1 + r) ** n - 1)
        return emi

    def loan_summary(self):
        emi = self.calculate_emi()
        total_payment = emi * self.months
        interest = total_payment - self.principal

        print("\n====== LOAN SUMMARY ======")
        print(f"Loan Amount     : ₹{self.principal}")
        print(f"Monthly EMI     : ₹{emi:.2f}")
        print(f"Total Interest  : ₹{interest:.2f}")
        print(f"Total Payment   : ₹{total_payment:.2f}")

        return emi, total_payment

    # -------- EMI Schedule -------- #

    def payment_schedule(self):

        emi = self.calculate_emi()
        balance = self.principal

        print("\nMonth | EMI | Interest | Principal | Balance")
        print("-" * 55)

        for month in range(1, self.months + 1):

            interest = balance * self.monthly_rate
            principal_paid = emi - interest
            balance -= principal_paid

            if balance < 0:
                balance = 0

            print(
                f"{month:3} | "
                f"{emi:8.2f} | "
                f"{interest:8.2f} | "
                f"{principal_paid:9.2f} | "
                f"{balance:9.2f}"
            )

    # -------- Save Record -------- #

    def save_record(self):
        emi, total = self.loan_summary()

        cursor.execute("""
        INSERT INTO emi_records(loan,rate,years,emi,total_payment)
        VALUES (?,?,?,?,?)
        """, (self.principal, self.rate,
              self.years, emi, total))

        conn.commit()
        print("✅ Calculation saved.")


# ---------------- HISTORY ---------------- #

def show_history():

    print("\n===== EMI HISTORY =====")

    cursor.execute("SELECT * FROM emi_records")
    records = cursor.fetchall()

    if not records:
        print("No records found.")
        return

    for r in records:
        print(
            f"Loan ₹{r[1]} | Rate {r[2]}% | "
            f"{r[3]} yrs | EMI ₹{r[4]:.2f}"
        )


# ---------------- LOAN COMPARISON ---------------- #

def compare_loans():

    print("\n--- Loan 1 ---")
    p1 = float(input("Loan Amount: "))
    r1 = float(input("Interest Rate: "))
    y1 = int(input("Years: "))

    print("\n--- Loan 2 ---")
    p2 = float(input("Loan Amount: "))
    r2 = float(input("Interest Rate: "))
    y2 = int(input("Years: "))

    loan1 = EMICalculator(p1, r1, y1)
    loan2 = EMICalculator(p2, r2, y2)

    emi1 = loan1.calculate_emi()
    emi2 = loan2.calculate_emi()

    print("\n===== COMPARISON =====")
    print(f"Loan 1 EMI: ₹{emi1:.2f}")
    print(f"Loan 2 EMI: ₹{emi2:.2f}")

    if emi1 < emi2:
        print("✅ Loan 1 is better option")
    else:
        print("✅ Loan 2 is better option")


# ---------------- MAIN MENU ---------------- #

def main():

    while True:
        print("\n====== EMI CALCULATOR ======")
        print("1. Calculate EMI")
        print("2. Payment Schedule")
        print("3. Compare Loans")
        print("4. View History")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice in ['1', '2']:

            loan = float(input("Loan Amount: "))
            rate = float(input("Interest Rate (%): "))
            years = int(input("Loan Tenure (Years): "))

            emi = EMICalculator(loan, rate, years)

            emi.loan_summary()
            emi.save_record()

            if choice == '2':
                emi.payment_schedule()

        elif choice == '3':
            compare_loans()

        elif choice == '4':
            show_history()

        elif choice == '5':
            print("Thank you!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()