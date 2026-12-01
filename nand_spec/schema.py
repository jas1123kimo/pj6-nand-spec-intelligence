from decimal import Decimal
import re

REQUIRED = {"vendor", "model", "command.read", "command.program", "command.erase", "timing.tCLS", "timing.tWP", "timing.tWH"}

def parse_value(key, raw):
    if key in {"vendor", "model"}:
        if not raw.strip():
            raise ValueError("Empty identity")
        return raw.strip()
    if key.startswith("command."):
        if not re.fullmatch(r"0x[0-9A-Fa-f]{2}(?:\s+0x[0-9A-Fa-f]{2})*", raw):
            raise ValueError("Invalid command sequence")
        return [v.upper().replace("0X", "0x") for v in raw.split()]
    if key.startswith("timing."):
        m = re.fullmatch(r"(min|max)\s+(\d+(?:\.\d+)?)\s+(ns|us)\s*;\s*condition=(.+)", raw)
        if not m:
            raise ValueError("Timing requires bound, value, unit and condition")
        bound, value, unit, condition = m.groups()
        ns = Decimal(value)*(1000 if unit == "us" else 1)
        if ns <= 0:
            raise ValueError("Timing must be positive")
        return {"bound": bound, "ns": float(ns), "condition": condition}
    raise ValueError("Unknown field: "+key)

def validate(fields):
    missing = REQUIRED-fields.keys()
    if missing:
        raise ValueError("Missing fields: "+", ".join(sorted(missing)))
    for key, field in fields.items():
        if not field["sources"]:
            raise ValueError("No provenance: "+key)
    return fields
