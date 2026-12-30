# First experiment proposal

Status: draft; no execution yet.

Target: Project Lifecycle Skill at an agreed commit, with one named host/version. Confirm the scenarios with its maintainers and the Skill Validator contributor. Do not run until the host, skill revision and isolation boundary are specified.

## Candidate scenario

In a synthetic project with a small, deliberately specified task, ask the agent to follow the pinned skill. Inspect the skill first and select one explicit, observable requirement (for example a required documented handoff if the pinned instructions actually require one). Define the expected artifact and acceptance criteria before execution.

Negative scenario: prepare a synthetic variant or counterexample that lacks the required observable artifact. The evaluator should not mark that case as passing. Do not infer agent intent from missing output.

## Procedure
1. Pin revisions and record host/version, configuration, permissions, prerequisites and cost.
2. Run the existing static checker if available; record its result independently.
3. Create an isolated disposable workspace and run the agreed scenario.
4. Collect sanitized observable evidence (artifact paths, relevant excerpts or logs).
5. Compare against predeclared assertions. Record pass, fail, blocked or not-tested; never replace missing evidence with a pass.
6. Repeat only if useful and feasible; record each run separately.
7. Document reproduction steps and limitations, including host access and nondeterminism.

The [example record](../examples/evidence.example.json) is illustrative, not a finalized schema or a real test result.

## Evidence observation proposal (open for discussion)

Following [issue #2](https://github.com/Intelligenza-Umana/iu-agent-assurance/issues/2) and the [review of PR #6](https://github.com/Intelligenza-Umana/iu-agent-assurance/pull/6#issuecomment-7261844850), this revised M0 draft places observations on individual required assertions, not on the scenario as a whole. It is not a finalized schema or validator contract.

A run has a distinct `run_id` and records the pinned skill and experiment/scenario revisions, host/version, permissions, procedure, cost and limitations. Each scenario lists its predeclared required assertions with stable IDs, an expected condition and a role: `setup` or `outcome`. A `setup` assertion establishes that the scenario's conditions were in place. An `outcome` assertion tests the behavior under review. Roles belong to the scenario definition and are fixed before execution. The [example definitions](../examples/scenarios.example.json) match the illustrative record. A run does not repeat the roles. It pins them: `scenario_id` names the definition, and `scenario_revision` is the full Git commit ID that contains it, committed before the run starts. A reviewer reads the definition at that commit, compares the assertion IDs and expected conditions, and takes the roles from there. In the illustrative record `scenario_revision` is `null` because nothing was run; an executed record with a `null` revision has no predeclared definition to compare against. A deterministic assertion means independent reviewers applying the same predeclared rule to the same evidence should reach the same result. Subjective judgments must be explicitly identified as such.

### Observation and assertion status

- `collected`: a relevant output or behavior was observed and cited in assertion evidence.
- `checked-absent`: a scoped check completed successfully and found no artifact or behavior in the specified scope. Record the path or scope, method, and time in the observation or referenced evidence. An unreadable location, timeout or incomplete search is not proof of absence.
- `not-collected`: no reliable observation was made or the check did not complete.

Proposed consistency rules for each required assertion:

- `pass` and `fail` require a non-blank `observed` description, a completed observation (`collected` or `checked-absent`) and at least one non-blank evidence reference.
- Any completed observation requires a non-blank description and at least one assertion evidence reference, including when its judgment is pending.
- `not-collected` requires `observed: null`, empty assertion evidence and either `blocked` or `not-tested`.
- `blocked` records an actual obstacle to the check or the judgment. A pending review is not an obstacle. If there is an obstacle, a separate `diagnostic_evidence` array may cite sanitized evidence about an incomplete check. Diagnostics are not proof that the assertion passed. They stay optional, because some obstacles leave nothing to cite. The structural check therefore accepts `blocked` without them, and that acceptance does not show that the obstacle was real. Confirming the obstacle is a human-review obligation. For this draft, diagnostic evidence is reserved for blocked assertions.
- `not-tested` with a completed observation means evidence was collected but the assertion has not yet been judged, and nothing prevents the judgment. This is a proposed interpretation to review before M0 closes; it never counts as a pass.

### Scenario outcome

A scenario has a nonempty set of required assertions declared before execution, and at least one of them is an `outcome` assertion. A definition with only `setup` assertions is structurally invalid. Derive its status from their statuses and roles, never from an arbitrary summary supplied by the agent. Missing, duplicate or unexpected assertion IDs are structurally invalid; compare against the predeclared scenario definition, not merely the entries present in the record.

Proposed aggregation order:

1. If any `setup` assertion is `fail` or `blocked`, the scenario is `blocked`. It is not judged as an agent failure.
2. Otherwise, if any `setup` assertion is `not-tested`, the scenario is `not-tested`.
3. Otherwise, only the `outcome` assertions count: if any fails, the scenario fails; otherwise, if all pass, it passes; otherwise, if any is blocked, it is blocked; otherwise, it is not-tested.

A scenario with no `setup` assertions starts at step 3. A malformed record is invalid, not a scenario outcome. Keep individual assertion outcomes visible so the scenario status does not hide a failed, blocked or incomplete check.

In a negative scenario, checking that a required artifact is absent establishes only the counterexample's setup. A separate required assertion must establish that the evaluator actually refused the counterexample. An observed acceptance fails that assertion; missing evidence of refusal cannot pass it.

Keep each repeat as a separate run record and report counts for all four statuses. Do not collapse variability into a separate flaky status.

### Synthetic review cases

See [illustrative record](../examples/evidence.example.json) and [regression cases](../examples/evidence-cases.example.json). These fixtures describe proposed outcomes, not executed agent experiments. In particular, compare a successfully checked empty directory with an unreadable directory. Only the former can support a checked-absent observation. The latter requires a blocked record with diagnostic evidence if available.

The [case check](../examples/check_evidence_cases.py) compares the regression cases with these draft rules. It also changes one rule at a time and lists the cases that notice. It needs Python 3 and no other packages. It is a synthetic review fixture: it runs no agent, and it does not choose an implementation language or define a validator contract. Run it from the repository root:

```
python examples/check_evidence_cases.py
```

Expected result, with exit code 0:

- 29 of 29 cases match the draft rules.
- 2 of 2 scenarios in the illustrative record match their definitions.
- 10 of 48 field combinations are accepted without diagnostics, and 3 of 48 with diagnostics.
- 24 of 24 changed rules are noticed by at least one case. This covers only the changes listed in the script.

Structural consistency does not prove that the cited evidence is genuine or supports the expected condition. Reviewers must inspect the sanitized evidence and the check's scope. All examples are fictional. Follow [SECURITY.md](../SECURITY.md); do not run the experiment until M0 scope and isolation are agreed.
