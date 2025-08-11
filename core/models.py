from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class FamilyStructure(BaseModel):
    spouse: Optional[str] = None
    children: List[str] = []
    grandchildren: List[str] = []

class ClientDiscoveryData(BaseModel):
    family_structure: FamilyStructure
    estate_goals: List[str]
    current_documents: List[str] = []
    missing_components: List[str] = []
    total_estate_value: str

class AssetOwnership(BaseModel):
    individual: Dict[str, str] = {}
    joint: Dict[str, str] = {}
    trust: Dict[str, str] = {}

class BeneficiaryConflict(BaseModel):
    asset: str
    document_says: str
    account_says: str

class BeneficiaryFlow(BaseModel):
    primary_beneficiaries: Dict[str, str]
    contingent_beneficiaries: Dict[str, str]

class AssetMappingData(BaseModel):
    assets_by_ownership: AssetOwnership
    beneficiary_conflicts: List[BeneficiaryConflict] = []
    beneficiary_flow: BeneficiaryFlow

class UnusedAllowances(BaseModel):
    annual_exclusion: str
    lifetime_exemption: str
    education_opportunities: List[str] = []
    medical_opportunities: List[str] = []

class RecommendedStrategy(BaseModel):
    strategy: str
    amount: str
    tax_savings: Optional[str] = None
    benefit: Optional[str] = None
    estate_reduction: Optional[str] = None

class ScenarioModeling(BaseModel):
    current_path: Dict[str, str]
    optimized_gifting: Dict[str, str]

class GiftingOptimizationData(BaseModel):
    unused_allowances: UnusedAllowances
    recommended_strategies: List[RecommendedStrategy]
    scenario_modeling: ScenarioModeling

class WorkspaceEnvelope(BaseModel):
    workspace_id: str
    client_discovery: Optional[ClientDiscoveryData] = None
    asset_mapping: Optional[AssetMappingData] = None
    gifting_optimization: Optional[GiftingOptimizationData] = None

class SimpleMsg(BaseModel):
    message: str
    data: dict = Field(default_factory=dict)
