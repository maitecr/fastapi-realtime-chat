from typing import Set
from fastapi import WebSocket


class ConnectionManager:
    """Keeps a set of active WebSocket connections and broadcasts messages."""


    def __init__(self) -> None:
        self.active_connections: Set[WebSocket] = set()


    async def connect(self, websocket: WebSocket) -> None:
        await websocket.accept()
        self.active_connections.add(websocket)


    def disconnect(self, websocket: WebSocket) -> None:
        self.active_connections.discard(websocket)


    async def broadcast(self, message: str) -> None:
        to_remove = []
        for connection in list(self.active_connections):
            try:
                await connection.send_text(message)
            except Exception:
                # connection likely closed
                to_remove.append(connection)
        for conn in to_remove:
            self.disconnect(conn)
