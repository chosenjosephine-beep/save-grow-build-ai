class GrowthIntelligence:

    def assess_growth(self, income, expenses):
        if income < 0 or expenses < 0:
            raise ValueError("Values cannot be negative")

        surplus = income - expenses

        return {
            "monthly_income": income,
            "monthly_expenses": expenses,
            "monthly_surplus": surplus,
            "growth_capacity": max(0, surplus)
        }
