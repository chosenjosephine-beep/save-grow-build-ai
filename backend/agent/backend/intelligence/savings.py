class SavingsIntelligence:

    def assess_savings(self, income, expenses):
        if income < 0 or expenses < 0:
            raise ValueError("Values cannot be negative")

        available = income - expenses

        return {
            "income": income,
            "expenses": expenses,
            "available_balance": available,
            "recommended_saving": max(0, available * 0.20)
        }
