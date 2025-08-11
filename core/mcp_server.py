from core.workspace import SharedWorkspace
from agents.client_discovery_agent import ClientDiscoveryAgent
from agents.asset_mapping_agent import AssetMappingAgent
from agents.gifting_optimization_agent import GiftingOptimizationAgent

class EstatePlanningMCP:
    def __init__(self, workspace: SharedWorkspace | None = None):
        self.workspace = workspace or SharedWorkspace()
        self.agents = {
            'client_discovery': ClientDiscoveryAgent(self.workspace),
            'asset_mapping': AssetMappingAgent(self.workspace),
            'gifting_optimization': GiftingOptimizationAgent(self.workspace)
        }

    async def process_estate_planning_request(self, workspace_id: str, client_data: dict):
        discovery = await self.agents['client_discovery'].process(workspace_id, client_data)
        assets = await self.agents['asset_mapping'].analyze(workspace_id, discovery)
        gifting = await self.agents['gifting_optimization'].optimize(workspace_id, assets)
        return {
            "client_discovery": discovery,
            "asset_mapping": assets,
            "gifting_optimization": gifting
        }
