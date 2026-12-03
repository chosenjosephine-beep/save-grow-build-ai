class WealthIntelligence:

    def assess_wealth(self, assets, liabilities):

        if assets < 0 or liabilities < 0:
            raise ValueError("Values cannot be negative")

        net_worth = assets - liabilities

        return {
            "total_assets": assets,
            "total_liabilities": liabilities,
            "net_worth": net_worth,
            "wealth_position": (
                "Positive" if net_worth > 0
                else "Negative" if net_worth < 0
                else "Balanced"
            )
        }
