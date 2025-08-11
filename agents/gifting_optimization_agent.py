from agents.base_agent import BaseAgent
from tools.tax_calculator import IRS2024, estimate_estate_tax, gifting_program
from core.utils import money_to_float

class GiftingOptimizationAgent(BaseAgent):
    def __init__(self, workspace):
        super().__init__("gifting_optimization", workspace)

    async def optimize(self, wsid: str, asset_analysis: dict):
        estate_value_s = "$4.2M"
        estate_value_f = money_to_float(estate_value_s)
        annual = IRS2024.ANNUAL_EXCLUSION * 3
        gp = gifting_program(estate_value_f, annual, years=10, growth_rate=0.04)
        est_current = estimate_estate_tax(estate_value_f, IRS2024.LIFETIME_EXEMPTION)
        est_optimized = estimate_estate_tax(gp["ending_estate"], IRS2024.LIFETIME_EXEMPTION)

        payload = {
            "unused_allowances": {
                "annual_exclusion": f"${annual:,} (assuming 3 recipients)",
                "lifetime_exemption": f"${IRS2024.LIFETIME_EXEMPTION/1_000_000:.2f}M remaining",
                "education_opportunities": ["529_funding", "direct_tuition_payments"],
                "medical_opportunities": ["direct_medical_payments"]
            },
            "recommended_strategies": [
                {"strategy":"Annual gifting to children", "amount": f"${annual:,}/year", "tax_savings":"demo-estimate"},
                {"strategy":"529 plan funding", "amount": "$75,000 front-loading", "benefit":"5 years advance gifting"},
                {"strategy":"Grantor trust funding", "amount": "$500,000", "estate_reduction":"Growth + income tax benefits"}
            ],
            "scenario_modeling": {
                "current_path": {"estate_tax_2035": f"${est_current:,.0f}"},
                "optimized_gifting": {"estate_tax_2035": f"${est_optimized:,.0f}", "total_savings": f"${(est_current-est_optimized):,.0f}"}
            }
        }
        return await self._update(wsid, payload)
