import asyncio
import websockets
import json
import random

async def send_packets():
    port = 8765
    uri = f"ws://localhost:{port}"

    print(f"🚀 Real-time Packet Generator running at {uri}")

    async with websockets.connect(uri) as ws:
        while True:
            packet = {
                "src_ip": f"192.168.1.{random.randint(1, 255)}",
                "dst_ip": f"10.0.0.{random.randint(1, 255)}",
                "src_port": random.randint(1000, 5000),
                "dst_port": random.randint(1000, 5000),
                "protocol": random.choice([6, 17, 1]),   # TCP/UDP/ICMP
                "duration": round(random.uniform(0.01, 1.5), 3),
                "packet_size": random.randint(50, 1500),
                "flag": random.choice([0, 1])
            }

            await ws.send(json.dumps(packet))
            print("Sent:", packet)

            await asyncio.sleep(0.3)

try:
    asyncio.run(send_packets())
except KeyboardInterrupt:
    print("🛑 Packet generator stopped by user.")