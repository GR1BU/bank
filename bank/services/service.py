from services.api_client import PrivatAPI
from services.utils import generate_dates

class ExchangeService:
    def __init__(self):
        self.api = PrivatAPI()

    async def get_exchange_rates(self, days: int, currencies: set):
        dates = generate_dates(days)
        result = []

        for date in dates:
            data = await self.api.fetch_rates(date)
            rates = {}

            for item in data.get("exchangeRate", []):
                ccy = item.get("currency")
                if ccy in currencies:
                    rates[ccy] = {
                        "sale": item.get("saleRate", item.get("saleRateNB")),
                        "purchase": item.get("purchaseRate", item.get("purchaseRateNB"))
                    }

            result.append({date: rates})

        return result
