from fastapi import FastAPI, WebSocket
from app.websocket_manager import manager
from app.database import engine, Base
from app.routers import applications, stats

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(applications.router)
app.include_router(stats.router)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    finally:
        manager.disconnect(websocket)
