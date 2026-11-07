# Humble

Private personal skill pack. Install once, then call `$poteto-mode`, `$how`, `$matt-implement`, or any bundled skill directly. `$humble <task>` remains the router. Originals retain their full procedures and references; a separate Codex adapter handles host differences.

## Install

Requires Git, Node.js **22.20 or newer**, and Git authentication with read access to private `HUMBLE25/humble`. For HTTPS, `gh auth login` followed by `gh auth setup-git` is one option. Do not put tokens in commands or URLs.

```powershell
$env:DISABLE_TELEMETRY = '1'
npx skills@1.7.6 add HUMBLE25/humble --skill '*' -a codex -g -y --copy
```

This uses the standard [skills CLI](https://github.com/vercel-labs/skills) and its [private Git installation support](https://github.com/vercel-labs/skills/blob/main/docs/cli-reference.md). Humble needs no public npm package or registry publication. `--skill '*'` installs the entire pack, including the shared `humble` store. Selecting a single wrapper without `humble` is unsupported; its instructions provide the full-pack repair command. `--copy` makes installation independent of the checkout and avoids Windows symlink privilege requirements. Refresh Codex discovery after installation.

The CLI can overwrite same-name skills. Review existing names before installation and back up customized Humble entries. Matt and Superpowers use prefixes to avoid common collisions. The canonical Codex global location is `~/.agents/skills`; do not retain a second old `humble` in `~/.codex/skills` after migration. The CLI does not install repository-level role TOMLs. They are optional: the adapter passes model/effort directly to supported Codex delegation tools.

From a local checkout:

```powershell
npx skills@1.7.6 add . --skill '*' -a codex -g -y --copy
```

The alternate PowerShell installer copies all skills and four optional roles to CODEX_HOME, otherwise `~/.codex`. It preflights every destination before writing; different files stop unless `-Force` follows review. File/directory conflicts and destination links are rejected even with Force. Unrelated files remain. It does not change config.toml and does not provide disk-failure transactional rollback.

```powershell
powershell -NoProfile -File .\scripts\install.ps1 -DestinationRoot C:\temp\humble-codex-test
```

## Update and Windows runtime

A `--copy` installation is a snapshot: pushing changes to GitHub does not update installed skills. Back up customized Humble entries, then rerun the full installation command above to refresh them. Keep maintained edits in the repository so a later reinstall does not lose them. Use a fresh chat if the current chat has already loaded an older procedure.

Cua Driver is a separate runtime; the skills CLI does not install it, register MCP, or start a service. Follow the [official Cua setup](https://cua.ai/docs/cua-driver/quickstart) if absent. Existing Cua MCP or CLI connections can be used after capability checks. The 0.38.0 trial is evidence for one tested workflow, not a required version or a guarantee for every Windows app. Original personal Computer Use instructions remain intact as an alternative within the user's scope.

## Use

- `$poteto-mode <task>` runs the full poteto workflow with applicable principles, dependencies and playbooks.
- `$humble poteto-mode <task>` selects the same original through the router.
- `$how <question>` and `$why <question>` run their originals directly.
- `$matt-implement <task>`, `$matt-tdd <task>` and `$pstack-tdd <task>` select the named source.
- `$superpowers-writing-plans <task>` and `$superpowers-verification-before-completion <task>` run the retained Superpowers procedures.
- `$humble-computer-use <task>` prefers Cua Driver background control through the [Windows adaptation](skills/humble/references/background-computer-use.md). The same route applies through `$humble` and poteto UI verification; foreground fallback is not automatic.
- `$humble route only: <task>` gives read-only routing advice.

All entry points are explicit-only. [The inventory](skills/humble/references/dependencies.json) lists every direct name and original. [The adapter](skills/humble/references/codex-overlay.md) applies to every entry point. Implementation always uses **gpt-6-astra / medium**, including the hardest changes; other roles have configurable defaults. `$setup-pstack` uses [Codex setup](skills/humble/references/setup-codex.md), not Cursor configuration.

## Included source

| Source | Included |
| --- | --- |
| pstack / Lauren Tan | Entire pinned pstack tree: all skills/principles, all poteto playbooks/references/scripts, agents, docs, assets and automation source |
| cursor-team-kit | Complete deslop, control-ui, control-cli directories and license |
| orchestrate and cursor-sdk | Complete plugin trees, including runner source, references and licenses |
| Matt Pocock | Complete selected grilling, grill-with-docs, domain-modeling, to-spec, to-tickets, implement, tdd, codebase-design, improve-codebase-architecture, diagnosing-bugs and code-review directories |
| Superpowers / Jesse Vincent | Complete verification-before-completion and writing-plans directories |
| Personal | computer-use-no-limit and all three instructional references |

[The manifest](skills/humble/manifest.json) pins commits, original paths and SHA-256 hashes. Vendor `SKILL.md` filenames become `ORIGINAL.md` without changing their bytes; wrappers load those shared originals. MIT notices remain with their source. The private personal snapshot asserts no redistribution license. [Provenance](skills/humble/references/provenance.md) explains regeneration.

Complete source inclusion does not supply Cursor cloud execution, Bugbot, automations, API credentials, Java/TLC, browser drivers or the Windows helper. The adapter checks capabilities at use time, preserves evidence gates and reports unavailable steps. No upstream runtime script runs during installation; full cross-host execution parity is not claimed.

## Verify

```powershell
python .\scripts\verify-vendor.py --report C:\temp\humble-vendor-result.txt
python .\scripts\test-install.py --report C:\temp\humble-installer-result.txt
python .\scripts\test-skills-cli.py --report C:\temp\humble-cli-result.txt
```

Create the report directory first. [Validation](validation/humble-validation.md) records observed checks, separately from untested live workflows. [Historical validation](validation/historical/workflow-and-installer-validation.md) concerns the retired gaba-* collection.
