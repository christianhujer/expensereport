import locale
from enum import Enum, unique, auto
from datetime import datetime
from typing import List
from abc import ABC, abstractmethod

@unique
class ExpenseType(Enum):
    DINNER = auto()
    BREAKFAST = auto()
    CAR_RENTAL = auto()

#creating the base class for all expenses,
#now we can add(extend) more expense types without modifying the existing code (OCP)
class Expense(ABC):
    def __init__(self, expense_type: ExpenseType, amount: int):
        self.expense_type = expense_type
        self.amount = amount

    @abstractmethod
    def is_meal(self) -> bool:
        ...
    @abstractmethod
    def is_over_limit(self) -> bool:
        ...

class DinnerExpense(Expense):

    def __init__(self, amount: int):
        super().__init__(ExpenseType.DINNER, amount)
        self.name = "Dinner"

    def is_meal(self) -> bool:
        return True

    def is_over_limit(self) -> bool:
        return self.amount > 5000

class BreakfastExpense(Expense):
    def __init__(self, amount: int):
        super().__init__(ExpenseType.BREAKFAST, amount)
        self.name = "Breakfast"

    def is_meal(self) -> bool:
        return True

    def is_over_limit(self) -> bool:
        return self.amount > 1000

class CarRentalExpense(Expense):
    def __init__(self, amount: int):
        super().__init__(ExpenseType.CAR_RENTAL, amount)
        self.name = "Car Rental"

    def is_meal(self) -> bool:
        return False

    def is_over_limit(self) -> bool:
        return False

class ExpenseReport:
    def print_report(self, expenses: List[Expense]):
        total = self.calculate_total(expenses)
        meals = self.calculate_meals(expenses)

        print("Expense Report", datetime.now().strftime(locale.nl_langinfo(locale.D_T_FMT)))

        for expense in expenses:
            meal_over_expenses_marker = "X" if expense.is_over_limit() else " "
            print(expense.name, "\t", expense.amount, "\t", meal_over_expenses_marker)

        print("Meals:", meals)
        print("Total:", total)

    #separating the calculation logic for both total and meals (SRP)
    def calculate_total(self, expenses: List[Expense]) -> int:
        total = 0
        for expense in expenses:
            total += expense.amount
        return total
    
    def calculate_meals(self, expenses: List[Expense]) -> int:
        meals = 0
        for expense in expenses:
            if expense.is_meal():
                meals += expense.amount
        return meals
