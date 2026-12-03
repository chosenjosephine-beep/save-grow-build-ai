from backend.intelligence.savings import SavingsIntelligence
from backend.intelligence.growth import GrowthIntelligence
from backend.intelligence.wealth import WealthIntelligence


class CentralAgent:

    def __init__(self):
        self.savings = SavingsIntelligence()
        self.growth = GrowthIntelligence()
        self.wealth = WealthIntelligence()

    def process_request(self, request, data):

        if request == "save":
            return self.savings.assess_savings(
                data["income"],
                data["expenses"]
            )

        elif request == "grow":
            return self.growth.assess_growth(
                data["income"],
                data["expenses"]
            )

        elif request == "build":
            return self.wealth.assess_wealth(
                data["assets"],
                data["liabilities"]
            )

        else:
            return {
                "error": "Unknown request"
            }
