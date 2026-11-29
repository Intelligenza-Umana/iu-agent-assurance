# IU Agent Assurance

**A community-driven initiative for reproducible AI-agent verification and evidence-based assurance.**

Status: **early exploration — no runtime implementation or compatibility claims yet.** Licensed under [Apache License 2.0](LICENSE).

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
- Start with the [beginner-friendly issues](https://github.com/Intelligenza-Umana/iu-agent-assurance/contribute) or browse [all open issues](https://github.com/Intelligenza-Umana/iu-agent-assurance/issues).
- Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).
- Discuss proposed changes before implementing major architectural decisions.

This is a community project: constructive disagreement and reproducible negative results are valuable contributions.

Part of [Intelligenza Umana](https://github.com/Intelligenza-Umana).

## Intelligenza Umana community

**Human intelligence. Artificial assistance.**

[Organization](https://github.com/Intelligenza-Umana) · [Website](https://intelligenza-umana-web.vercel.app/) · [Discord](https://discord.gg/Zt85ZYEXAA) · [Onboarding](https://github.com/Intelligenza-Umana/intelligenza-umana/blob/main/community/ONBOARDING.md) · [Good first issues](https://github.com/search?q=org%3AIntelligenza-Umana+is%3Apublic+is%3Aissue+is%3Aopen+no%3Aassignee+label%3A%22good+first+issue%22&type=issues)

Contributions to public projects are welcome from everyone, regardless of experience. Organization membership and Discord are optional. Discuss scope in an issue before starting work, then submit a focused pull request with verification evidence and limitations. Use English for shared GitHub discussions.

To become an organization member, [submit a membership request](https://github.com/Intelligenza-Umana/intelligenza-umana/issues/new?template=membership_request.md). The Discord numeric user ID is optional; the issue is public, so you may provide it privately instead. A maintainer reviews requests manually and sends an official GitHub invitation if approved. Sentinel is configured to assign the Contributor role on Discord entry; the Member role is assigned manually only after identity and accepted GitHub membership are verified. Neither membership nor a Discord role automatically grants repository write access.

Follow the [code of conduct](https://github.com/Intelligenza-Umana/intelligenza-umana/blob/main/community/CODE_OF_CONDUCT.md) and [private security reporting policy](https://github.com/Intelligenza-Umana/intelligenza-umana/blob/main/SECURITY.md). Each project retains its own license, maturity and verification requirements.
