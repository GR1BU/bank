import asyncio
import websockets
from services.service import ExchangeService
from aiofile import AIOFile
from aiopath import AsyncPath

LOG_FILE = AsyncPath("logs/exchange.log")

async def log_command(cmd: str):
    async with AIOFile(LOG_FILE, "a") as af:
        await af.write(f"{cmd}\n")

async def handle_client(websocket, path):
    async for message in websocket:
        if message.startswith("exchange"):
            parts = message.split()

            days = 1
            if len(parts) > 1 and parts[1].isdigit():
                days = min(10, int(parts[1]))

            await log_command(message)

            service = ExchangeService()
            result = await service.get_exchange_rates(days, {"USD", "EUR"})

            await websocket.send(str(result))
        else:
            await websocket.send(f"Ви написали: {message}")

async def main():
    async with websockets.serve(handle_client, "localhost", 8765):
        print("WebSocket сервер запущено на ws://localhost:8765")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
