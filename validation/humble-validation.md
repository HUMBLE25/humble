# Humble packaging validation

Recorded 2026-11-04 against the uncommitted Humble restructure. This is packaging evidence, not a full workflow runtime verdict. The report in historical/ describes only the retired abbreviated gaba-* collection.

## Observed results

- `python scripts/verify-vendor.py --upstream-root C:/Windows/Temp/humble-sources --personal-source <original computer-use-no-limit directory> --report C:/Windows/Temp/humble-vendor-result.txt` exited 0. All 62 vendored file hashes matched; public file bytes matched pinned Git blobs, personal file bytes matched the original local snapshot. Each public source's selected paths were enumerated from its pinned Git tree and matched the manifest, including every file in the selected complete directories.
- The same verifier checked 33 maintained local links, exactly one discoverable SKILL.md, four parseable role TOMLs, and implementation model gpt-6-astra with medium effort. Source examples and reference-only poteto links are not misrepresented as validated executable dependencies.
- Skill-creator `quick_validate.py skills/humble` exited 0 with `Skill is valid!`.
- `python scripts/test-install.py --report C:/Windows/Temp/humble-installer-result.txt` exited 0. Fresh isolated install matched source hashes; identical reinstall preserved them; a late differing role file failed before any partial write; Force replaced the reviewed conflict; parent-file and target-directory conflicts failed even with Force; unrelated destination content survived. Test outputs remain in OS temporary destinations, not the real Codex home.
- Whitespace checks pass for authored files. Vendored originals retain upstream whitespace and the personal snapshot's original line endings; normalizing them would break byte fidelity.

An initial test-harness run exposed a Windows child-process console interaction that made Python stdout flush fail. Both validators now launch subprocesses with CREATE_NO_WINDOW on Windows and support explicit file reports. The host stdout issue was intermittent across sessions, so file-report mode avoids stdout dependence. Both standalone reruns completed with exit 0 and the explicit result files above. The installer itself was not credited with a pass from the failed harness run.

## Source inventory

| Source | Pinned revision | Files |
| --- | --- | ---: |
| Matt Pocock | 4ae2317ddb22b046e26455e4f9c9b3aaaf62212d | 31 |
| pstack in cursor/plugins | bb68f2365eceafa0cb2d253112f675acf5f144cc | 24 |
| Superpowers | 22f0b463e7a5e579904dd6211a520321035526f7 | 3 |
| Personal snapshot | 2026-11-04, no Git pin | 4 |

This includes 11 Matt procedures, two executable pstack procedures and one reference-only poteto-mode original with six selected playbooks, two Superpowers procedures, and one personal Windows procedure. Three upstream MIT licenses and selected-directory metadata are included in the counts.

## Integration check

The coordinating session independently reran pinned-source verification and the installer suite with file reports; both exited 0. It then installed Humble into the personal Codex home and compared all 72 installed files with the repository bytes: all matched. The former nine gaba-* skills and four roles were moved into a personal backup outside skill discovery. A separate read-only review found no material routing or compatibility defect; it did not execute the upstream workflows.

## Runtime limits

No live Windows UI, authenticated elevated helper, external tracker publication, model switching, independent review fan-out, or full task pipeline was exercised. The installer reparse-point guard is retained but was not exercised by this new test run. Original byte fidelity and local link closure do not demonstrate behavioral equivalence across agent hosts. No global installation, commit, push, or product-repository change was performed by this validation.
