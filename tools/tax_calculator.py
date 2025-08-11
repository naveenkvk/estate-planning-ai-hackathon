from dataclasses import dataclass

@dataclass
class IRS2024:
    ANNUAL_EXCLUSION: int = 18_000
    LIFETIME_EXEMPTION: int = 13_610_000
    GST_EXEMPTION: int = 13_610_000

def annual_exclusion_capacity(num_recipients: int, used: int = 0) -> int:
    return IRS2024.ANNUAL_EXCLUSION * num_recipients - used

def front_load_529(amount: int) -> dict:
    per_year = amount / 5
    return {"per_year_reportable": per_year, "years": 5}

def estimate_estate_tax(estate_value: float, exemption_remaining: float) -> float:
    taxable = max(0.0, estate_value - exemption_remaining)
    return taxable * 0.40

def gifting_program(estate_value: float, yearly_gifts: float, years: int = 10, growth_rate: float = 0.04):
    ev = estate_value
    total_gifts = 0.0
    for _ in range(years):
        ev = ev * (1 + growth_rate) - yearly_gifts
        total_gifts += yearly_gifts
    return {"ending_estate": ev, "total_gifted": total_gifts}
