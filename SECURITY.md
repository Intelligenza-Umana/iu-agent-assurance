# Security and safe experiments

This project is exploratory and is not a security certification tool.

Run agent experiments in disposable synthetic workspaces with least privilege. Do not grant access to personal files, production systems, real repositories, credentials, or unrestricted network access. Document permitted filesystem, network and tool operations before execution. Use mocks for destructive operations. A temporary directory alone is not a security sandbox.

Sanitize logs, prompts, tool traces and reports before publishing. Do not publish secrets or exploitable details about a live system. For sensitive findings, use GitHub's private vulnerability reporting if available; otherwise contact a maintainer privately before disclosure. Do not put sensitive evidence in public issues.

A passing static check or runtime scenario never proves universal compatibility, security, or deterministic behavior.
