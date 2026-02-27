from fastapi import FastAPI, WebSocket
import asyncio
import random

app = FastAPI()

@app.get("/health")
async def health():
    return {"ok": True}

@app.websocket("/ws")
async def websocket(ws: WebSocket):
    await ws.accept()
    t = 0
    while True:
        data = [{
            "device_id": f"dev-{i}",
            "x": random.uniform(-2, 2),
            "y": random.uniform(-2, 2),
            "z": random.uniform(-1, 1),
            "temp_c": random.uniform(25, 35),
            "battery_v": random.uniform(3.6, 4.2),
            "rssi_dbm": random.randint(-80, -40)
        } for i in range(5)]
        await ws.send_json({"type": "telemetry_batch", "data": data})
        await asyncio.sleep(0.1)