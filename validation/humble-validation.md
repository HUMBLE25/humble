# Humble packaging validation

Recorded 2026-11-04 for the complete directly callable skill pack. This is packaging and installation evidence, not a full workflow runtime verdict.

## Observed checks

- `python scripts/verify-vendor.py --upstream-root C:/Windows/Temp/humble-sources --personal-source <original computer-use-no-limit directory> --report C:/Windows/Temp/humble-vendor-result.txt` exited 0. All **710 vendor files** matched SHA-256 and their pinned Git blobs or personal snapshot. Complete selected directory inventories matched the pinned trees.
- The verifier checks **81 discoverable entry points**, every original's direct wrapper, shared-original links and four optional role TOMLs. Implementation remains gpt-6-astra / medium. It does not claim every illustrative link inside unchanged upstream documentation is a local executable dependency.
- `python scripts/test-install.py --report C:/Windows/Temp/humble-installer-result.txt` exited 0. Fresh isolated full-pack install matched source hashes; identical reinstall preserved them; late role-file conflict failed before any partial write; Force replaced reviewed content; parent-file and target-directory conflicts failed even with Force; unrelated content survived. The reparse-point guard is retained but not exercised in this run.
- `python scripts/test-skills-cli.py --report C:/Windows/Temp/humble-cli-result.txt` exited 0 using Node **v24.19.0** and **skills@1.7.6**. It ran `npx --yes skills@1.7.6 add C:/dev/humble --skill '*' -a codex -g -y --copy --json` with an isolated home, CODEX_HOME and telemetry disabled. The destination was the fixture's **.agents/skills**. All 81 entries and 878 source files matched repository bytes; 261 installed entrypoint links resolved. There were no symlinks and no agent TOMLs installed. The standard path uses overlay role parameters directly.
- Authored-file whitespace checks passed. Original vendor whitespace remains unchanged.
- All 81 entry points passed skill-creator `quick_validate.py` with Python UTF-8 mode. Initial checks caught an upstream description longer than 1024 characters and angle-bracket placeholders; only wrapper descriptions were adapted. The original frontmatter remains byte-identical. UTF-8 mode avoids the local Windows cp949 default decoding error.

## Included source

| Source | Pinned revision | Files |
| --- | --- | ---: |
| Matt Pocock | 4ae2317ddb22b046e26455e4f9c9b3aaaf62212d | 31 |
| Cursor plugins selection | bb68f2365eceafa0cb2d253112f675acf5f144cc | 672 |
| Superpowers | 22f0b463e7a5e579904dd6211a520321035526f7 | 3 |
| Personal snapshot | 2026-11-04 | 4 |

There are 58 pstack leaf skills, including **24 principles**, and three Benny automation skill sources; all **23 poteto playbooks** are present. Required deslop/control-ui/control-cli directories, complete orchestrate and cursor-sdk trees and their licenses are included. Eleven Matt skills, two Superpowers skills, the personal skill and the Humble router complete the 81 entry points. Every original is byte-preserved; only the discoverable wrapper metadata and Codex adapter differ.

## Limits

No Cursor cloud job, recurring automation, live UI, elevated helper, Java/TLC verification, external publication, model dispatch, independent multi-model fan-out or full task pipeline was exercised. Complete instructional dependency coverage does not demonstrate execution parity across hosts. Scripts are bundled but not executed by installation.

The previous report's personal-install evidence concerned the older single-entry Humble package and is superseded by this pack's checks. The report under historical/ concerns the retired gaba-* collection.


## Authenticated personal installation (2026-11-04)

The coordinating session pushed revision `62481fd` to `HUMBLE25/humble` and confirmed that the repository remained private. It then ran `npx --yes skills@1.7.6 add HUMBLE25/humble --skill '*' -a codex -g -y --copy --json` with telemetry disabled. The authenticated GitHub installation exited 0.

All 81 skills were installed under the user's `.agents/skills`, including 24 principle skills. Comparison of 878 installed source files passed: vendor bytes matched exactly; authored text matched allowing Git checkout line-ending normalization. `npx --yes skills@1.7.6 list -g -a codex --json` exited 0 and reported all 81 entries as tracked from `HUMBLE25/humble`, including `poteto-mode`, `how` and `why`.

After confirming the old installation had no user edits, the previous `.codex/skills/humble` and four optional role TOMLs were moved to a timestamped personal backup. No unrelated skills were removed. The execution limitations above still apply; successful installation is not evidence of a live end-to-end workflow run.

## Background Windows adaptation (2026-11-07)

The Humble overlay now routes Windows UI verification through background-computer-use.md for both the router and direct personal entry point. Original personal files remain unchanged. The guidance incorporates the 2026-11-06 Cua Driver 0.38.0 Classic trial: prompt entry, synthetic text attachment, submission and correct code response. The file picker required discovery of its own process/window. Local raw evidence is in C:/temp/humble-cua-classic-eval/REPORT.md and sibling artifacts; those machine-local files are not distributed with this repository.

The trial's continuous segment covered 113.95 seconds and 10,870 samples. The target windows were never observed as foreground, but 207 samples had an unknown foreground HWND. Clipboard sequence remained unchanged. No final human coexistence feedback was received. This is a narrow workflow observation, not proof of all Windows inputs or GABA protection.

Validation of the authored update: vendor verifier passed (710 original files, 279 maintained links, 81 entries, four optional roles); skill-creator validation passed for humble and humble-computer-use; authored whitespace checks passed. Router and direct entry both load the same overlay; its explicit runtime adaptation takes precedence over the preserved original's Sky initialization. No live UI test was rerun for this documentation update. Installed files were compared against the preceding committed baseline and had no differences after line-ending normalization.
