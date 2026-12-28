from expense_report import ExpenseReport, DinnerExpense, BreakfastExpense, CarRentalExpense


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    expense1 = DinnerExpense(7500)
    expense2 = BreakfastExpense(1000)
    expense3 = CarRentalExpense(5000)
    ExpenseReport().print_report([expense1, expense2, expense3])

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
