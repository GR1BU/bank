import aiohttp
from datetime import datetime

class PrivatAPI:
    BASE_URL = "https://api.privatbank.ua/p24api/exchange_rates?json&date="

    async def fetch_rates(self, date: str):
        url = self.BASE_URL + date
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status != 200:
                    raise Exception(f"Помилка запиту: {response.status}")
                return await response.json()
