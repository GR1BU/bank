import sys
import asyncio
from services.service import ExchangeService

async def main():
    if len(sys.argv) < 2:
        print("Вкажіть кількість днів: py main.py 3")
        return

    days = int(sys.argv[1])
    if days > 10:
        print("❗ Максимум можна запитати дані за 10 днів.")
        return

    currencies = ["EUR", "USD"]
    if len(sys.argv) > 2:
        currencies += sys.argv[2].upper().split(",")

    service = ExchangeService()
    result = await service.get_exchange_rates(days, set(currencies))

    print(result)

if __name__ == "__main__":
    asyncio.run(main())
