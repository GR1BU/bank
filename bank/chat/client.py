import asyncio
import websockets

async def main():
    async with websockets.connect("ws://localhost:8765") as ws:
        print("Підключено до чату. Пишіть повідомлення.")

        while True:
            message = input("> ")
            await ws.send(message)
            reply = await ws.recv()
            print(f"[Сервер]: {reply}")

if __name__ == "__main__":
    asyncio.run(main())
