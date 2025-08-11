from fastapi import APIRouter, WebSocket
from core.mcp_server import EstatePlanningMCP
from core.workspace import SharedWorkspace
from api.websockets import hub

router = APIRouter()
workspace = SharedWorkspace()
orchestrator = EstatePlanningMCP(workspace)

@router.get("/health")
async def health():
    return {"status":"ok"}

@router.post("/process/{workspace_id}")
async def process(workspace_id: str, client_payload: dict):
    result = await orchestrator.process_estate_planning_request(workspace_id, client_payload)
    await hub.broadcast(workspace_id, {"type":"snapshot", "data": result})
    return result

@router.websocket("/ws/{workspace_id}")
async def ws_endpoint(websocket: WebSocket, workspace_id: str):
    await hub.connect(workspace_id, websocket)
    try:
        await websocket.send_json({"type":"connected", "workspace_id":workspace_id})
        while True:
            msg = await websocket.receive_text()
            if msg.strip().lower() == "ping":
                await websocket.send_json({"type":"pong"})
    except Exception:
        pass
    finally:
        hub.disconnect(workspace_id, websocket)
