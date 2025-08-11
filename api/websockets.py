from typing import Dict, Set
from fastapi import WebSocket

class WorkspaceSocketHub:
    def __init__(self):
        self._rooms: Dict[str, Set[WebSocket]] = {}

    def _room(self, workspace_id: str) -> Set[WebSocket]:
        return self._rooms.setdefault(workspace_id, set())

    async def connect(self, workspace_id: str, websocket: WebSocket):
        await websocket.accept()
        self._room(workspace_id).add(websocket)

    def disconnect(self, workspace_id: str, websocket: WebSocket):
        room = self._rooms.get(workspace_id)
        if room and websocket in room:
            room.remove(websocket)

    async def broadcast(self, workspace_id: str, message: dict):
        room = self._rooms.get(workspace_id, set())
        dead = []
        for ws in list(room):
            try:
                await ws.send_json(message)
            except Exception:
                dead.append(ws)
        for ws in dead:
            self.disconnect(workspace_id, ws)

hub = WorkspaceSocketHub()
