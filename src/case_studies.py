"""Deterministic implementations for five synthetic engineering case studies."""
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def validate_requirements(requirements):
    """Return structural validation issues; an empty list means no issues found."""
    issues, seen = [], set()
    if not requirements:
        return ["No requirements provided"]
    for i, record in enumerate(requirements, 1):
        rid = record.get("id")
        if not isinstance(rid, str) or not rid.strip():
            issues.append(f"Row {i}: missing ID")
        elif rid.strip() in seen:
            issues.append(f"Row {i}: duplicate ID")
        else:
            seen.add(rid.strip())
        desc = record.get("description")
        if not isinstance(desc, str) or not desc.strip():
            issues.append(f"Row {i}: missing description")
        criteria = record.get("criteria")
        if not isinstance(criteria, list) or not criteria or any(not isinstance(c, str) or not c.strip() for c in criteria):
            issues.append(f"Row {i}: invalid acceptance criteria")
    return issues


def process_response(status, payload):
    """Validate a decoded JSON fixture and return normalized records."""
    if type(status) is not int or not 200 <= status < 300:
        raise ValueError("Unsuccessful HTTP status")
    if not isinstance(payload, dict) or not isinstance(payload.get("items"), list):
        raise ValueError("Expected an items list")
    result, seen = [], set()
    for item in payload["items"]:
        if not isinstance(item, dict) or type(item.get("id")) is not int:
            raise ValueError("Invalid record ID")
        name = item.get("name")
        if not isinstance(name, str) or not name.strip() or item["id"] in seen:
            raise ValueError("Invalid name or duplicate ID")
        seen.add(item["id"])
        result.append({"id": item["id"], "name": name.strip()})
    return result


def triage(reports):
    """Return copied reports with priority scores, highest first."""
    scores = {"critical": 4, "high": 3, "medium": 2, "low": 1}
    result = []
    for report in reports:
        severity = report.get("severity")
        reproducible = report.get("reproducible")
        if severity not in scores or type(reproducible) is not bool:
            raise ValueError("Invalid severity or reproducibility")
        result.append({**report, "priority": scores[severity] * 2 + int(reproducible)})
    return sorted(result, key=lambda report: report["priority"], reverse=True)


def _decimal(value):
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError("Invalid monetary value") from exc
    if not result.is_finite() or result < 0:
        raise ValueError("Expected a finite nonnegative value")
    return result


def cart_total(items, discount=0):
    """Calculate the discounted total; each item is a (price, quantity) pair."""
    rate = _decimal(discount)
    if rate > 100:
        raise ValueError("Discount exceeds 100 percent")
    total = Decimal(0)
    for price, quantity in items:
        if type(quantity) is not int or quantity < 0:
            raise ValueError("Invalid quantity")
        total += _decimal(price) * quantity
    return (total * (1 - rate / 100)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def release_readiness(checks, approved=False):
    """Evaluate declared evidence, not the underlying external systems."""
    pending = []
    for name in ("tests", "review", "privacy"):
        entry = checks.get(name)
        if not isinstance(entry, dict) or entry.get("passed") is not True or not isinstance(entry.get("evidence"), str) or not entry["evidence"].strip():
            pending.append(name)
    if approved is not True:
        pending.append("human approval")
    return {"ready": not pending, "pending": pending}
