"""Offline illustrative plan checks; never calls Sitecore."""
import json
import sys
from pathlib import Path


def validate(plan):
    if not isinstance(plan, dict):
        return ["Plan must be an object"]
    errors = []
    if plan.get("environment") != "sandbox":
        errors.append("Only sandbox plans are supported")
    if not isinstance(plan.get("site"), str) or not plan["site"].strip():
        errors.append("Site is required")
    if plan.get("status") != "pending-review":
        errors.append("Plan must remain pending review")
    if plan.get("publish") is not False:
        errors.append("Publication must be disabled")
    ops = plan.get("operations")
    if not isinstance(ops, list) or not ops:
        return errors + ["Operations must be a nonempty list"]
    seen = set()
    for op in ops:
        if not isinstance(op, dict):
            errors.append("Invalid operation")
            continue
        kind, name = op.get("kind"), op.get("name")
        if kind not in ("create-content-type", "create-component"):
            errors.append("Unsupported operation")
        if not isinstance(name, str) or not name.strip():
            errors.append("Operation name is required")
            continue
        key = (str(kind), name.casefold().strip())
        if key in seen:
            errors.append("Duplicate operation")
        seen.add(key)
        if kind == "create-content-type":
            fields = op.get("fields")
            if not isinstance(fields, list) or not fields or not all(isinstance(f, str) and f.strip() for f in fields):
                errors.append("Content type needs nonempty field labels")
        if kind == "create-component":
            target = op.get("content_type")
            if not isinstance(target, str) or ("create-content-type", target.casefold().strip()) not in seen:
                errors.append("Component must reference a preceding planned content type")
    return errors


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("Usage: python validate_plan.py PLAN.json")
        errors = validate(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        errors = [str(exc)]
    print("\n".join(errors) if errors else "Local checks passed; human review still required. No remote action taken.")
    sys.exit(bool(errors))
