from typing import Dict

def _percent_to_value(pct_str: str) -> float:
    s = pct_str.strip().replace('%','')
    try:
        return float(s)
    except:
        return 0.0

def build_sankey(primary: Dict[str, str], contingent: Dict[str, str]) -> dict:
    nodes = ["Estate"]
    node_index = {"Estate": 0}

    def add_node(name: str) -> int:
        if name not in node_index:
            node_index[name] = len(nodes)
            nodes.append(name)
        return node_index[name]

    links = []
    for ben, pct in primary.items():
        si = node_index["Estate"]
        ti = add_node(ben)
        links.append({"source": si, "target": ti, "value": _percent_to_value(pct)})

    for ben, pct in contingent.items():
        label = f"{ben} (contingent)"
        ti = add_node(label)
        parent = "Children" if "Children" in primary else "Estate"
        si = add_node(parent)
        parent_val = _percent_to_value(primary.get(parent, pct))
        links.append({"source": si, "target": ti, "value": parent_val})

    return {"nodes": nodes, "links": links}
