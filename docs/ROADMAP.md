# Roadmap — proposed, subject to community review

## M0 — Establish a shared problem and scope
- Gather concrete verification difficulties and compare existing evaluation tools.
- Coordinate with IU Skill Validator and agree the first host/version.
- Define one positive and one negative scenario using a pinned skill revision.
- Agree the minimum evidence fields and safe execution boundary.

## M1 — Reproduce one experiment
- Prepare a disposable synthetic workspace.
- Run static validation and the agreed runtime scenarios separately.
- Record expected and observed behavior, evidence, status and limitations.
- Ask another contributor to reproduce the experiment; document access and cost constraints.

## M2 — Decide whether to automate
Based on M1 evidence, evaluate existing tools versus a minimal companion runner. Agree on language, interfaces, report format and scope before implementation. No framework, monorepo or host adapter has been selected.

## Future candidates (not committed)
Repeated behavioral evaluation, CI, permissions checks, MCP verification, dashboard, additional hosts.

## Non-goals
Replacing Skill Validator, claiming all hosts are supported, security certification, production execution with real data or credentials.
