from datetime import date
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("travel-reimbursement-policy-tools")
POLICY = {
    "POL-CAT-01": "Eligible: economy airfare, lodging, meals within per-diem, ground transport, and conference fees for documented business purposes.",
    "POL-CAT-02": "Ineligible: alcohol, minibar, spa, gym, personal entertainment, personal shopping, gifts, fines, penalties, and late fees.",
    "POL-PD-01": "Meals cap: $75 per day.", "POL-PD-02": "Lodging cap: $200 per night.",
    "POL-PD-03": "Ground transport cap: $50 per day.",
    "POL-AIR-01": "Economy airfare only; business/first class requires manual review for possible pre-approval.",
    "POL-RCT-01": "Itemized receipt required for any line item over $25; airfare and lodging always require receipts.",
    "POL-RCT-02": "Missing required receipt routes the claim to manual review.",
    "POL-APR-01": "Total <= $500 may be auto-approved if fully compliant.",
    "POL-APR-02": "Total > $500 and <= $2,000 is manager approval if fully compliant.",
    "POL-APR-03": "Total > $2,000 requires director/manual review.",
    "POL-TIME-01": "Claims must be submitted within 30 days of trip end."
}
@mcp.tool()
def policy_lookup(policy_id: str = "") -> dict:
    """Retrieve one policy by ID, or return the full policy knowledge base."""
    if policy_id:
        return {policy_id: POLICY[policy_id]} if policy_id in POLICY else {"error": "Unknown policy ID"}
    return POLICY
@mcp.tool()
def receipt_completeness_check(items: list[dict]) -> dict:
    """Check receipt requirements for expense items."""
    missing = []
    for n, item in enumerate(items, 1):
        required = item.get("category") in {"airfare", "lodging"} or float(item.get("amount", 0)) > 25
        if required and not item.get("receipt_attached", False):
            missing.append({"item": n, "category": item.get("category"), "description": item.get("description", "")})
    return {"missing_docs": missing, "all_required_present": not missing, "policy_refs": ["POL-RCT-01", "POL-RCT-02"]}
@mcp.tool()
def per_diem_limit_checker(items: list[dict]) -> dict:
    """Calculate meal, lodging and ground-transport policy caps."""
    caps = {"meals": ("days", 75), "lodging": ("nights", 200), "ground_transport": ("days", 50)}
    rows = []
    for n, item in enumerate(items, 1):
        cat, amount = item.get("category"), float(item.get("amount", 0))
        cap = None
        if cat in caps:
            unit, rate = caps[cat]
            cap = rate * max(int(item.get(unit, 1)), 1)
        allowed = min(amount, cap) if cap is not None else amount
        rows.append({"item_index": n, "category": cat, "claimed": amount, "cap": cap,
                     "policy_allowed": allowed, "excess": amount - allowed})
    return {"items": rows}
@mcp.tool()
def duplicate_claim_detector(claim_id: str, submitted_claim_ids: list[str]) -> dict:
    """Check whether a claim ID appears more than once in a batch."""
    count = submitted_claim_ids.count(claim_id)
    return {"duplicate": count > 1, "occurrences": count}
@mcp.tool()
def approval_threshold_checker(amount: float) -> dict:
    """Return approval tier for a policy-eligible amount."""
    if amount > 2000:
        return {"tier": "DIRECTOR_MANUAL_REVIEW", "manual_review_required": True, "policy_refs": ["POL-APR-03"]}
    if amount > 500:
        return {"tier": "MANAGER_APPROVAL", "manual_review_required": False, "policy_refs": ["POL-APR-02"]}
    return {"tier": "AUTO_APPROVE", "manual_review_required": False, "policy_refs": ["POL-APR-01"]}
@mcp.tool()
def submission_date_validator(trip_end: str, submitted_date: str) -> dict:
    """Validate submission within 30 days after trip end (YYYY-MM-DD)."""
    days = (date.fromisoformat(submitted_date) - date.fromisoformat(trip_end)).days
    return {"days_after_trip_end": days, "late": days > 30, "policy_refs": ["POL-TIME-01"]}
if __name__ == "__main__":
    mcp.run(transport="stdio")
