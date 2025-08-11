from agents.base_agent import BaseAgent
from tools.flow_diagram_generator import build_sankey

class AssetMappingAgent(BaseAgent):
    def __init__(self, workspace):
        super().__init__("asset_mapping", workspace)

    async def analyze(self, wsid: str, discovery_result: dict):
        fs = discovery_result.get("family_structure", {}) if isinstance(discovery_result, dict) else {}
        spouse = fs.get("spouse") or "Spouse"
        children = fs.get("children") or []
        grandchildren = fs.get("grandchildren") or []

        children_bucket = "Children" if children else "Heirs"
        contingent_label = "Grandchildren" if grandchildren else "Contingent Heirs"

        flow = {
            "primary_beneficiaries": {spouse: "60%", children_bucket: "40%"},
            "contingent_beneficiaries": {contingent_label: "100%"}
        }

        payload = {
            "assets_by_ownership": {
                "individual": {"primary_residence": "$800k", "investment_account": "$1.2M"},
                "joint": {"joint_savings": "$300k", "vacation_home": "$500k"},
                "trust": {"revocable_trust": "$1.4M"}
            },
            "beneficiary_conflicts": [
                {"asset": "401k_account", "document_says": spouse, "account_says": "Estate"},
                {"asset": "life_insurance", "document_says": f"{children_bucket} equally", "account_says": f"{spouse} 100%"}
            ],
            "beneficiary_flow": flow,
            "sankey": build_sankey(flow["primary_beneficiaries"], flow["contingent_beneficiaries"])
        }
        return await self._update(wsid, payload)
