class BaseAgent:
    def __init__(self, name, workspace):
        self.name = name
        self.workspace = workspace

    async def _update(self, wsid: str, payload):
        await self.workspace.update(wsid, self.name, payload)
        return payload
