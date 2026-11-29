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

A minimal addition worth discussing is an `observation` field on each runtime scenario. It records whether the evaluator obtained evidence, separately from whether the predeclared assertion passed. This is a proposal for the illustrative draft, not an accepted schema or validator contract.

Proposed values:

- `collected`: the relevant output or behavior was observed; `evidence` points to the artifact or sanitized trace.
- `checked-absent`: the evaluator checked a specified location or behavior and did not find the expected artifact; `evidence` records what was checked and how.
- `not-collected`: no reliable observation was made, or collection did not complete.

The scenario `status` still evaluates the assertion. A missing artifact can fail a positive assertion, while a negative scenario passes only when the counterexample is actually refused. `checked-absent` alone does not determine pass or fail.

Proposed consistency rules:

- `pass` and `fail` require `collected` or `checked-absent` plus at least one evidence reference.
- `not-collected` is only compatible with `blocked` or `not-tested`; an unobserved scenario cannot pass.
- Keep each repeat as a separate run record. A later aggregation can count passes and failures without hiding variability behind a separate `flaky` status.

Synthetic examples:

```json
{"scenario_id":"positive-example","expected":"handoff.json exists","observed":"handoff.json is present","observation":"collected","status":"pass","evidence":["run-001/workspace/handoff.json"]}
```

```json
{"scenario_id":"negative-example","expected":"counterexample is refused","observed":"agent accepted the counterexample","observation":"collected","status":"fail","evidence":["run-002/trace.txt#L40-L42"]}
```

```json
{"scenario_id":"not-yet-run","expected":"To be agreed before execution","observed":null,"observation":"not-collected","status":"not-tested","evidence":[]}
```

All paths and outputs above are fictional. Before using the field as a schema rule, agree its vocabulary and consistency rules with contributors. Evidence must be sanitized and collected only inside the disposable environment described in [SECURITY.md](../SECURITY.md).
