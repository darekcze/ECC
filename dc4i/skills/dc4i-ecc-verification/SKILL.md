---
name: dc4i-ecc-verification
description: "Verify completed work against the existing task acceptance criteria and independent evidence before release."
license: MIT
metadata:
  origin: DC4I ECC adaptation
  version: 0.1.0
---

# dc4i-ecc-verification

Start from the existing task definition and baseline revision. Use the project's own documented build, type-check, lint, test and security commands when authorized. Preserve command, exit code, relevant output and revision; never print secret values.
Check:
- Task identity and acceptance criteria, changed paths and diff.
- Relevant functional tests, negative paths and regression coverage.
- Security, data boundaries, permissions, release and rollback constraints.
- Actual deployment/runtime evidence only when explicitly part of the task.
Return PASS, FAIL, BLOCKED or UNKNOWN for each criterion, with evidence. A successful worker exit, simulated result, or installed file is not proof of acceptance. Do not mark the goal complete without its required review. No automatic release or live mutation.

## Provenance
Adapted from ECC v2.2.3 (MIT, Affaan Mustafa). Upstream reference paths: skills/verification-loop/SKILL.md. Follow the host's actual permissions and canonical project instructions.
