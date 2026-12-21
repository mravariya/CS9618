"""Topic 7: synthetic decision-support models, not legal or ethical verdicts.
Python 3.10+, standard library only; no accounts, downloads or external services.
"""
from math import isfinite


def _nonnegative(value):
    if type(value) not in (int, float) or not isfinite(value) or value < 0:
        raise ValueError("Expected a finite nonnegative number")


def eligible(card, required, budget):
    """Filter FICTIONAL supplied rights/cost facts, not real licence compatibility.
    card: dict with numeric cost and rights list/tuple/set of strings.
    required: list/tuple/set of strings. No support/quality/legal inference.
    """
    _nonnegative(budget)
    if not isinstance(card, dict) or "cost" not in card or "rights" not in card:
        raise ValueError("Expected cost and rights")
    _nonnegative(card["cost"])
    for values in (card["rights"], required):
        if not isinstance(values, (list, tuple, set)) or any(not isinstance(v, str) for v in values):
            raise ValueError("Expected a collection of right labels")
    return card["cost"] <= budget and set(required).issubset(set(card["rights"]))


def missing_credit(records):
    """Return (component name, missing metadata fields), in input/field order.
    Nonempty strings required for source, version, licence and credit. Name must
    be a nonempty string. Complete metadata does not prove permission/compliance.
    """
    result = []
    for record in records:
        if not isinstance(record, dict) or not isinstance(record.get("name"), str) or not record["name"].strip():
            raise ValueError("Expected a component name")
        absent = [field for field in ("source", "version", "licence", "credit")
                  if not isinstance(record.get(field), str) or not record[field].strip()]
        if absent:
            result.append((record["name"], absent))
    return result


def selection_rate(selected, total):
    """Synthetic selection fraction; no fairness/legal conclusion."""
    if type(selected) is not int or type(total) is not int or total <= 0 or not 0 <= selected <= total:
        raise ValueError("Expected 0 <= selected <= positive total integers")
    return selected / total


def rate_gap(a_selected, a_total, b_selected, b_total):
    """Absolute difference in fractions, not percentage points until x100."""
    return abs(selection_rate(a_selected, a_total) - selection_rate(b_selected, b_total))


def energy_kwh(watts, hours, runs=1):
    """Constant-power operating electricity only; not a lifecycle/carbon model."""
    _nonnegative(watts)
    _nonnegative(hours)
    if type(runs) is not int or runs < 0:
        raise ValueError("Expected nonnegative integer run count")
    return watts * hours * runs / 1000


def review_gaps(plan):
    """Check nonempty text fields only; content truth/quality requires people.
    Return missing fields in fixed order; no score or automatic approval.
    """
    if not isinstance(plan, dict):
        raise ValueError("Expected review-plan dictionary")
    fields = ("stakeholders", "evidence", "risks", "safeguards", "owner", "review_trigger")
    return [field for field in fields
            if not isinstance(plan.get(field), str) or not plan[field].strip()]
