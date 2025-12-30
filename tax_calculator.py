def calculate_tax():
    print("Filing Statuses: 0-Single, 1-Married Jointly, 2-Married Separately, 3-Head of Household")
    status = int(input("Enter the filing status: "))
    income = float(input("Enter the taxable income: "))

    tax = 0
    if status == 0:
        if income <= 8350:
            tax = income * 0.10
        elif income <= 33950:
            tax = (8350 * 0.10) + (income - 8350) * 0.15
        elif income <= 82250:
            tax = (8350 * 0.10) + (33950 - 8350) * 0.15 + (income - 33950) * 0.25
        elif income <= 171550:
            tax = (8350 * 0.10) + (33950 - 8350) * 0.15 + (82250 - 33950) * 0.25 + (income - 82250) * 0.28
        elif income <= 372950:
            tax = (8350 * 0.10) + (33950 - 8350) * 0.15 + (82250 - 33950) * 0.25 + (171550 - 82250) * 0.28 + (income - 171550) * 0.33
        else:
            tax = (8350 * 0.10) + (33950 - 8350) * 0.15 + (82250 - 33950) * 0.25 + (171550 - 82250) * 0.28 + (372950 - 171550) * 0.33 + (income - 372950) * 0.35

    elif status == 1:
        if income <= 16700:
            tax = income * 0.10
        elif income <= 67900:
            tax = (16700 * 0.10) + (income - 16700) * 0.15
        else:
            tax = income * 0.35 

    print(f"Your total tax is: ${tax:,.2f}")

calculate_tax()