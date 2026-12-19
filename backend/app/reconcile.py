"""Reference reconciliation for synthetic normalized flat files only."""
from collections import defaultdict
from pathlib import Path
import csv
import json
import re

PERIOD = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")
TPID = re.compile(r"^DEMO-[0-9]{3}$")
MAX_CENTS = 10**12
POTENTIAL_FIELDS = {"tpid","period","potential_cents","license_model","territory"}
ACTUAL_FIELDS = {"event_id","tpid","period","meter_code","amount_cents"}
COVERAGE_FIELDS = {"tpid","period","arc_complete","ahb_complete"}

def require_fields(row, required, source):
    missing = sorted(required - set(row))
    if missing:
        raise ValueError(f"Missing {source} fields: {','.join(missing)}")

def validate_license_model(value):
    if value not in {"SA","PAYG_ONLY","UNKNOWN"}:
        raise ValueError("Unsupported license model")

def key(row):
    require_fields(row, {"tpid","period"}, "account/period")
    tpid, period = row["tpid"], row["period"]
    if not TPID.fullmatch(tpid) or not PERIOD.fullmatch(period):
        raise ValueError("Invalid synthetic account or period")
    return tpid, period

def money(value, *, nonnegative=False):
    if not re.fullmatch(r"-?[0-9]+", value):
        raise ValueError("Amounts must be integer USD cents")
    amount = int(value)
    if abs(amount) > MAX_CENTS or (nonnegative and amount < 0):
        raise ValueError("Amount outside demo constraints")
    return amount

def flag(value):
    if value not in {"true", "false"}:
        raise ValueError("Coverage requires explicit boolean")
    return value == "true"

def index_unique(rows):
    result = {}
    for row in rows:
        k = key(row)
        if k in result:
            raise ValueError("Duplicate account/period input")
        result[k] = row
    return result

def reconcile(potentials, actuals, coverage, mapping):
    if not isinstance(mapping, dict) or not isinstance(mapping.get("routes"), dict):
        raise ValueError("Invalid mapping registry")
    if not isinstance(mapping.get("version"), str) or not mapping["version"]:
        raise ValueError("Missing mapping version")
    if set(mapping["routes"].values()) - {"ARC","AHB","EXCLUDED"}:
        raise ValueError("Unsupported mapping route")

    for row in potentials:
        require_fields(row, POTENTIAL_FIELDS, "potential")
        key(row)
        money(row["potential_cents"], nonnegative=True)
        validate_license_model(row["license_model"])
        if row.get("currency") not in {None,"USD"}:
            raise ValueError("Unsupported currency")
    for row in coverage:
        require_fields(row, COVERAGE_FIELDS, "coverage")
        key(row)
        flag(row["arc_complete"])
        flag(row["ahb_complete"])

    p_index = index_unique(potentials)
    c_index = index_unique(coverage)
    sums = defaultdict(lambda: {"ARC": 0, "AHB": 0})
    issues = defaultdict(set)
    seen = {}
    keys = set(p_index) | set(c_index)
    for row in actuals:
        require_fields(row, ACTUAL_FIELDS, "actual")
        k = key(row)
        keys.add(k)
        if row.get("currency") not in {None,"USD"}:
            raise ValueError("Unsupported currency")
        eid = row["event_id"]
        if not eid:
            raise ValueError("Missing stable event ID")
        if eid in seen:
            if seen[eid] != row:
                raise ValueError("Conflicting actual event ID")
            continue
        seen[eid] = row
        amount = money(row["amount_cents"])
        route = mapping["routes"].get(row["meter_code"])
        if route in {"ARC", "AHB"}:
            sums[k][route] += amount
        elif route != "EXCLUDED":
            issues[k].add("UNMAPPED_METER")
    results = []
    for k in sorted(keys):
        p, c = p_index.get(k), c_index.get(k)
        potential = money(p["potential_cents"], nonnegative=True) if p else None
        reasons = set(issues[k])
        if p is None:
            reasons.add("MISSING_POTENTIAL")
        arc_ok = flag(c["arc_complete"]) if c else False
        ahb_ok = flag(c["ahb_complete"]) if c else False
        if not arc_ok:
            reasons.add("ARC_INCOMPLETE")
        if not ahb_ok:
            reasons.add("AHB_INCOMPLETE")
        observed_arc, observed_ahb = sums[k]["ARC"], sums[k]["AHB"]
        complete = not reasons
        capture = observed_arc + observed_ahb if complete else None
        gap = potential - capture if complete else None
        if capture is not None and abs(capture) > MAX_CENTS:
            raise ValueError("Aggregate exceeds demo constraints")
        segment = "Review"
        if not complete:
            segment = "Unknown"
        elif potential == 0 and p["license_model"] == "PAYG_ONLY" and capture == 0:
            segment = "Protect"
        elif potential > 0:
            segment = "Protect" if capture >= potential else "Connect" if capture <= 0 else "Grow"
        results.append(dict(tpid=k[0], period=k[1], territory=p["territory"] if p else None,
            currency="USD", rule_version=mapping["version"],
            potential_cents=potential, observed_arc_cents=observed_arc, observed_ahb_cents=observed_ahb,
            arc_cents=observed_arc if complete else None, ahb_cents=observed_ahb if complete else None,
            captured_cents=capture, signed_gap_cents=gap, ranking_gap_cents=max(0,gap) if complete else None,
            status="COMPLETE" if complete else "BLOCKED", exceptions=sorted(reasons),
            segment=segment, overcapture=gap < 0 if complete else None))
    return results

def load_results(data_dir: Path):
    def read(name, required):
        with (data_dir / name).open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames is None:
                raise ValueError(f"Missing header: {name}")
            headers = set(reader.fieldnames)
            if headers != required:
                raise ValueError(f"Invalid {name} header")
            return list(reader)
    mapping = json.loads((data_dir / "meter-map.json").read_text(encoding="utf-8"))
    return reconcile(
        read("potential.csv", POTENTIAL_FIELDS),
        read("actual.csv", ACTUAL_FIELDS),
        read("coverage.csv", COVERAGE_FIELDS),
        mapping,
    )

def summarize(rows):
    complete = [r for r in rows if r["status"] == "COMPLETE"]
    fields = ["potential_cents","arc_cents","ahb_cents","captured_cents","signed_gap_cents","ranking_gap_cents"]
    return {"accounts":len(rows), "complete_accounts":len(complete),
            "blocked_accounts":len(rows)-len(complete), "currency":"USD",
            **{f:sum(r[f] for r in complete) if complete else None for f in fields}}
