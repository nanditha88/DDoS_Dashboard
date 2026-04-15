import asyncio
import websockets
import json

async def handler(ws):
    print("📡 Client connected.")
    try:
        async for message in ws:
            await ws.send(message)
    except:
        print("❌ Client disconnected.")

async def main():
    port = 8765
    print(f"🟢 WebSocket Server running at ws://localhost:{port}")
    async with websockets.serve(handler, "localhost", port):
        await asyncio.Future()

asyncio.run(main())