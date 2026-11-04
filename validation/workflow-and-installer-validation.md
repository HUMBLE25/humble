# Workflow and installer validation report

Validation date: 2026-11-04 (Asia/Seoul). Validated implementation: `33fb344`.

This report records the checks performed on the router, bundled workflows, and installer, their results, and remaining gaps. It is not an executable skill or proof that later revisions pass. After a new validation run, record its date, revision, evidence, and outcome; Git history preserves earlier reports.

Scope: nine bundled skills, four Codex agent definitions, and personal installer. This is instruction and installation validation, not product E2E or a model benchmark.

## Executed checks

- All nine skills passed skill-creator `quick_validate.py` with Python `-X utf8` (the host's default cp949 cannot decode the router's Unicode arrows).
- All four agent TOMLs parsed; implementation remains `gpt-6-astra` / `medium`.
- Installer tests in an isolated destination passed: fresh installation, identical reinstall, a conflicting late file blocks all writes, explicit forced replacement, and parent-file/leaf-directory conflicts.
- Independent read-only agent assessed six synthetic requests against the actual skill instructions: ongoing TDD, harness maintenance without product context, UI-only protection evidence, Layer 1 research evaluation, refactor without a baseline, and an unclear new feature. The expected stage, missing evidence, and implementation model constraint were preserved.
- That review identified unclear final-review ordering. The verifier now requires review of the final tested diff and repeats implementation → verification → review after fixes.

## Replay

Run the route-only scenarios in README against current artifacts. For installation, run `powershell -NoProfile -File scripts/install.ps1 -DestinationRoot <isolated-directory>`, rerun unchanged, then alter one installed file and confirm a normal reinstall fails before writing any files. Use `-Force` only for the deliberate replacement case.

## Not established

The synthetic review does not establish live dispatch for every configured role, product protected-send behavior, detection accuracy, or a fully autonomous multi-stage task. Those require separate runs and original evidence. Model recommendations remain provisional.
