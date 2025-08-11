import re

MONEY_RE = re.compile(r"\$?([0-9]+(?:\.[0-9]+)?)([mkMK])?")

def money_to_float(s: str) -> float:
    s = s.replace(',', '').strip()
    m = MONEY_RE.match(s.replace('$',''))
    if not m:
        return float(s)
    val = float(m.group(1))
    mod = m.group(2)
    if mod:
        if mod.lower() == 'm':
            val *= 1_000_000
        elif mod.lower() == 'k':
            val *= 1_000
    return val

def percent_to_float(p: str) -> float:
    p = p.strip().replace('%','')
    return float(p)/100.0
