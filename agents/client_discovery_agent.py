from agents.base_agent import BaseAgent
from tools.document_parser import parse_pdfs

class ClientDiscoveryAgent(BaseAgent):
    def __init__(self, workspace):
        super().__init__("client_discovery", workspace)

    async def process(self, wsid: str, client_data: dict):
        payload = {
            "family_structure": client_data.get("family_structure", {}),
            "estate_goals": client_data.get("estate_goals", []),
            "current_documents": client_data.get("current_documents", []),
            "missing_components": [],
            "total_estate_value": client_data.get("total_estate_value", "$0")
        }
        return await self._update(wsid, payload)
