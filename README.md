# IU Agent Assurance

**A community-driven initiative for reproducible AI-agent verification and evidence-based assurance.**

Status: **early exploration — no runtime implementation or compatibility claims yet.** Licensed under MIT.

## Why this project exists

A well-formed skill package is not proof that an agent follows its instructions. A successful demonstration is not proof of reliability. Developers need a reproducible way to describe expected behavior, observe actual behavior and record failures, uncertainty and untested cases.

IU Agent Assurance explores this problem with the community, starting with a small experiment rather than a preselected technology stack.

## Proposed direction

- Static package validation: reuse [IU Skill Validator](https://github.com/Intelligenza-Umana/iu-skill-validator), not replace it.
- Runtime verification: define scenarios for a named agent host and version.
- Behavioral evaluation: specify observable assertions and record variability when repeated runs are possible.
- Evidence reporting: distinguish static checks, runtime results, and untested behavior.

Later possibilities include CI integration, MCP verification and a dashboard. These are not commitments.

## First milestone: one reproducible experiment

Use [Project Lifecycle Skill](https://github.com/Intelligenza-Umana/iu-project-lifecycle-skill) at a pinned revision, one agreed host/version, and a disposable synthetic workspace. Define an expected behavior and a negative scenario before running anything. Record environment, procedure, expected and observed behavior, evidence and limitations. Coordinate with the existing Skill Validator milestone rather than start competing work.

See the [roadmap](docs/ROADMAP.md), [experiment proposal](docs/EXPERIMENT.md), and [illustrative evidence record](examples/evidence.example.json).

## Get involved

Everyone is welcome, including people outside Intelligenza Umana. No membership or paid AI account is required for documentation, design or fixture reviews.

- Read the [original RFC](https://github.com/Intelligenza-Umana/intelligenza-umana/issues/20).
- Browse [open issues](https://github.com/Intelligenza-Umana/iu-agent-assurance/issues).
- Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).
- Discuss proposed changes before implementing major architectural decisions.

This is a community project: constructive disagreement and reproducible negative results are valuable contributions.

Part of [Intelligenza Umana](https://github.com/Intelligenza-Umana).
