# Project handoff

## Current state
Repository initialized with community documentation, an exploratory roadmap and an illustrative evidence record. MIT license retained. No runtime runner, static validator implementation, production integration, or automated test suite exists.

## Next steps
- Discuss M0 questions with contributors.
- Coordinate with the Skill Validator milestone.
- Choose one host/version and pin the skill revision.
- Define positive and negative scenarios and isolation requirements before execution.

## Verification
Documentation, examples and a synthetic check of the example cases only. No agent runtime test has been performed. Architecture and implementation language remain open.
## Evidence observation proposal — issue #2

Added a proposed `observation` state to the experiment guidance and illustrative runtime records, separating evidence collection from the scenario outcome. Positive, negative and not-yet-run fictional records show the distinction. The proposal remains open; no schema or validator contract was accepted, and no runtime experiment or tests were run. No change to the Skill Validator project. Next: discuss the field vocabulary and consistency rules with contributors before implementation.

## Assertion-level evidence revision (M0 discussion)

Proposed required assertion IDs, scoped absence checks, separate blocker diagnostics, per-assertion consistency rules and scenario outcome aggregation. The illustrative record is still unexecuted. Added synthetic regression cases for setup-only evidence, missing/duplicate assertions, incomplete checks, invalid field combinations and pending judgment. The pending-judgment meaning and aggregation precedence remain proposals, not accepted interfaces. No runtime runner or Skill Validator changes; no agent experiment performed. Next: review the draft with contributors, then agree the host, pinned skill revision, scenario definitions and isolation boundary before M1.

## Setup and outcome roles (M0 discussion, follow-up to #7)

Proposed a `setup` or `outcome` role for each required assertion, the matching aggregation order and the difference between `blocked` and a pending judgment. The regression cases now declare roles in `required_assertions`, and 13 cases were added. Added `examples/check_evidence_cases.py`, a synthetic check of the cases against the draft rules. It is not a test suite for an implementation, a validator or a runner. These rules remain proposals. No agent experiment was performed.

After the 2026-12-16 review, added `examples/scenarios.example.json` with the required IDs and roles, and described how a run pins a definition with `scenario_id` and `scenario_revision`. Roles are not repeated in the run record. Clarified that confirming the obstacle behind `blocked` is a human-review obligation. Next: maintainer review of both points.
