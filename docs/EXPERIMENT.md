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

A run has a distinct `run_id` and records the pinned skill and experiment/scenario revisions, host/version, permissions, procedure, cost and limitations. Each scenario lists its predeclared required assertions with stable IDs and an expected condition. A deterministic assertion means independent reviewers applying the same predeclared rule to the same evidence should reach the same result. Subjective judgments must be explicitly identified as such.

### Observation and assertion status

- `collected`: a relevant output or behavior was observed and cited in assertion evidence.
- `checked-absent`: a scoped check completed successfully and found no artifact or behavior in the specified scope. Record the path or scope, method, and time in the observation or referenced evidence. An unreadable location, timeout or incomplete search is not proof of absence.
- `not-collected`: no reliable observation was made or the check did not complete.

Proposed consistency rules for each required assertion:

- `pass` and `fail` require a non-blank `observed` description, a completed observation (`collected` or `checked-absent`) and at least one non-blank evidence reference.
- Any completed observation requires a non-blank description and at least one assertion evidence reference, including when its judgment is pending.
- `not-collected` requires `observed: null`, empty assertion evidence and either `blocked` or `not-tested`.
- `blocked` records a blocker; a separate `diagnostic_evidence` array may cite sanitized evidence about an incomplete check. Diagnostics are not proof that the assertion passed. For this draft, diagnostic evidence is reserved for blocked assertions.
- `not-tested` with a completed observation means evidence was collected but the assertion has not yet been judged. This is a proposed interpretation to review before M0 closes; it never counts as a pass.

### Scenario outcome

A scenario has a nonempty set of required assertions declared before execution. Derive its status from their outcomes, never from an arbitrary summary supplied by the agent. Missing, duplicate or unexpected assertion IDs are structurally invalid; compare against the predeclared scenario definition, not merely the entries present in the record.

Proposed aggregation order: if any required assertion fails, the scenario fails; otherwise, if all pass, it passes; otherwise, if any is blocked, it is blocked; otherwise, it is not-tested. A malformed record is invalid, not a scenario outcome. Keep individual assertion outcomes visible so an aggregate fail does not hide other incomplete checks.

In a negative scenario, checking that a required artifact is absent establishes only the counterexample's setup. A separate required assertion must establish that the evaluator actually refused the counterexample. An observed acceptance fails that assertion; missing evidence of refusal cannot pass it.

Keep each repeat as a separate run record and report counts for all four statuses. Do not collapse variability into a separate flaky status.

### Synthetic review cases

See [illustrative record](../examples/evidence.example.json) and [regression cases](../examples/evidence-cases.example.json). These fixtures describe proposed outcomes, not executed agent experiments. In particular, compare a successfully checked empty directory with an unreadable directory. Only the former can support a checked-absent observation. The latter requires a blocked record with diagnostic evidence if available.

Structural consistency does not prove that the cited evidence is genuine or supports the expected condition. Reviewers must inspect the sanitized evidence and the check's scope. All examples are fictional. Follow [SECURITY.md](../SECURITY.md); do not run the experiment until M0 scope and isolation are agreed.
