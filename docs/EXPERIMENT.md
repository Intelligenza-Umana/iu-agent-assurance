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
