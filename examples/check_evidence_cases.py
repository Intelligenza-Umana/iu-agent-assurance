"""Synthetic consistency check for evidence-cases.example.json.

This is a review fixture for the draft rules in docs/EXPERIMENT.md. It runs no
agent and reads no evidence. It is not a validator contract or a choice of
implementation language. It needs Python 3 and no other packages.

Run from the repository root:

    python examples/check_evidence_cases.py

It does four things:
1. Compares each case with the draft rules.
2. Compares the illustrative record with the scenario definitions (IDs and
   expected conditions). It does not check a pinned revision.
3. Counts the field combinations that the rules accept for one assertion.
4. Changes one rule at a time and lists the cases that notice the change.

`blocked` is accepted without diagnostic evidence. That says nothing about
whether the obstacle was real; a human reviewer confirms it.

The exit code is 1 if a case or scenario differs, a count changes, or no case
notices a changed rule.
"""
import json
import sys
from itertools import product
from pathlib import Path

OBSERVATIONS = ("collected", "checked-absent", "not-collected")
STATUSES = ("pass", "fail", "blocked", "not-tested")
ROLES = ("setup", "outcome")

# One entry for each changed rule. The draft rules use none of them.
MUTATIONS = {
    "null_only": "only null counts as a missing description",
    "any_evidence": "a list with a blank evidence reference is enough",
    "fail_unchecked": "fail has no requirements of its own",
    "absent_unchecked": "checked-absent needs no description or evidence when pending",
    "completed_no_evidence": "a pending completed observation needs no evidence",
    "completed_no_description": "a pending completed observation needs no description",
    "uncollected_description": "not-collected may have a description",
    "uncollected_evidence": "not-collected may have assertion evidence",
    "diagnostics_anywhere": "diagnostic evidence is allowed with any status",
    "empty_allowed": "an empty set of required assertions is allowed",
    "duplicates_allowed": "duplicate assertion IDs are allowed",
    "missing_allowed": "missing assertion IDs are allowed",
    "extra_allowed": "unexpected assertion IDs are allowed",
    "no_outcome_allowed": "a scenario with no outcome assertion is allowed",
    "roles_ignored": "setup and outcome assertions are combined (earlier order)",
    "setup_fail_is_fail": "a failed setup fails the scenario",
    "setup_fail_ignored": "a failed setup does not block the scenario",
    "setup_blocked_ignored": "a blocked setup does not block the scenario",
    "setup_pending_ignored": "a pending setup does not stop the outcome",
    "setup_pending_blocks": "a pending setup blocks the scenario",
    "setup_pending_first": "a pending setup comes before a failed or blocked setup",
    "outcome_blocked_first": "a blocked outcome comes before a failed outcome",
    "outcome_pending_first": "a pending outcome comes before a failed outcome",
    "outcome_pending_before_blocked": "a pending outcome comes before a blocked outcome",
}


def present(value):
    return isinstance(value, str) and value.strip() != ""


def assertion_ok(a, m=frozenset()):
    observation, status = a["observation"], a["status"]
    if observation not in OBSERVATIONS or status not in STATUSES:
        return False
    if "null_only" in m:
        described = a["observed"] is not None
    else:
        described = present(a["observed"])
    if "any_evidence" in m:
        cited = bool(a["evidence"])
    else:
        cited = any(present(e) for e in a["evidence"])
    completed = observation != "not-collected"

    if status == "fail" and "fail_unchecked" in m:
        return not a["diagnostic_evidence"]
    if status in ("pass", "fail"):
        if not (completed and described and cited):
            return False
    elif completed:
        skip = observation == "checked-absent" and "absent_unchecked" in m
        if not skip:
            if not cited and "completed_no_evidence" not in m:
                return False
            if not described and "completed_no_description" not in m:
                return False
    else:
        if a["observed"] is not None and "uncollected_description" not in m:
            return False
        if a["evidence"] and "uncollected_evidence" not in m:
            return False
    if a["diagnostic_evidence"] and status != "blocked":
        return "diagnostics_anywhere" in m
    return True


def outcome_status(statuses, m=frozenset()):
    if "outcome_pending_first" in m:
        order = ("not-tested", "fail", "blocked")
    elif "outcome_blocked_first" in m:
        order = ("blocked", "fail", "not-tested")
    elif "outcome_pending_before_blocked" in m:
        order = ("fail", "not-tested", "blocked")
    else:
        order = ("fail", "blocked", "not-tested")
    for status in order:
        if status in statuses:
            return status
    return "pass"


def scenario_status(case, m=frozenset()):
    required = case["required_assertions"]
    roles = {r["assertion_id"]: r["role"] for r in required}
    ids = [a["assertion_id"] for a in case["assertions"]]
    if len(roles) != len(required) or not set(roles.values()) <= set(ROLES):
        return "invalid"
    if not required and "empty_allowed" not in m:
        return "invalid"
    if required and "outcome" not in roles.values() and "no_outcome_allowed" not in m:
        return "invalid"
    if len(set(ids)) != len(ids) and "duplicates_allowed" not in m:
        return "invalid"
    if set(roles) - set(ids) and "missing_allowed" not in m:
        return "invalid"
    if set(ids) - set(roles) and "extra_allowed" not in m:
        return "invalid"
    if not all(assertion_ok(a, m) for a in case["assertions"]):
        return "invalid"

    if "roles_ignored" in m:
        return outcome_status([a["status"] for a in case["assertions"]], m)
    groups = {"setup": [], "outcome": []}
    for a in case["assertions"]:
        # An unexpected ID gets here only when a mutation allows it.
        groups[roles.get(a["assertion_id"], "outcome")].append(a["status"])
    setup = groups["setup"]
    if "setup_pending_first" in m and "not-tested" in setup:
        return "not-tested"
    if "fail" in setup and "setup_fail_ignored" not in m:
        return "fail" if "setup_fail_is_fail" in m else "blocked"
    if "blocked" in setup and "setup_blocked_ignored" not in m:
        return "blocked"
    if "not-tested" in setup and "setup_pending_ignored" not in m:
        return "blocked" if "setup_pending_blocks" in m else "not-tested"
    return outcome_status(groups["outcome"], m)


def accepted(diagnostics):
    count = 0
    for observation, status, text, evidence in product(
        OBSERVATIONS, STATUSES, (None, "text"), ([], ["reference"])
    ):
        count += assertion_ok({
            "observation": observation, "status": status, "observed": text,
            "evidence": evidence, "diagnostic_evidence": diagnostics,
        })
    return count


def matches_definition(run, definitions):
    """Same required IDs and expected conditions, and valid roles with an outcome."""
    required = definitions.get(run["scenario_id"], [])
    declared = sorted((r["assertion_id"], r["expected"]) for r in required)
    recorded = sorted((a["assertion_id"], a["expected"]) for a in run["assertions"])
    roles = {r["role"] for r in required}
    return declared == recorded and "outcome" in roles and roles <= set(ROLES)


def main():
    path = Path(__file__).with_name("evidence-cases.example.json")
    cases = json.loads(path.read_text(encoding="utf-8"))["cases"]
    ok = True

    matched = 0
    for case in cases:
        got = scenario_status(case)
        if got == case["expected_status"]:
            matched += 1
        else:
            ok = False
            print(f"DIFFERS {case['case_id']}: "
                  f"expected {case['expected_status']}, got {got}")
    print(f"cases: {matched} of {len(cases)} match the draft rules")

    record = json.loads(path.with_name("evidence.example.json").read_text(encoding="utf-8"))
    scenarios = json.loads(path.with_name("scenarios.example.json").read_text(encoding="utf-8"))
    definitions = {s["scenario_id"]: s["required_assertions"] for s in scenarios["scenarios"]}
    same = sum(matches_definition(run, definitions) for run in record["runtime"])
    ok = ok and same == len(record["runtime"])
    print(f"illustrative record: {same} of {len(record['runtime'])} "
          "scenarios match their definitions")

    plain, with_diagnostics = accepted([]), accepted(["reference"])
    ok = ok and (plain, with_diagnostics) == (10, 3)
    print(f"combinations accepted: {plain} of 48 without diagnostics, "
          f"{with_diagnostics} of 48 with diagnostics")

    noticed = 0
    for name, text in MUTATIONS.items():
        hits = [c["case_id"] for c in cases
                if scenario_status(c, frozenset([name])) != c["expected_status"]]
        noticed += bool(hits)
        print(f"{'noticed' if hits else 'MISSED '} {text}: "
              f"{', '.join(hits) or 'no case'}")
    ok = ok and noticed == len(MUTATIONS)
    print(f"changed rules: {noticed} of {len(MUTATIONS)} noticed")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
