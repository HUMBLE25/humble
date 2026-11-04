# Configure pstack roles in Codex

Use this adapter for the complete original `setup-pstack` procedure. Read that
original first. Model discovery, current-state inspection, a reviewable role
table, validation and confirmation still apply. Cursor rule files and Cursor
model slugs do not configure Codex.

The default table is in [codex-overlay.md](codex-overlay.md). It works immediately
through supported spawn arguments; role TOMLs are optional. For persistent
user-requested customization, use `$CODEX_HOME/humble-models.json` or
`~/.codex/humble-models.json` when CODEX_HOME is unset. Read this file when present
before selecting a non-implementation role. Shape:

```json
{
  "requirements": {"model": "gpt-6.1-sol", "effort": "high"},
  "design": {"model": "gpt-6.1-sol", "effort": "xhigh"},
  "implementation": {"model": "gpt-6-astra", "effort": "medium"},
  "verification": {"model": "gpt-6-astra", "effort": "high"}
}
```

Enumerate models and effort levels from the actual session API. Validate each
chosen pair before writing. An invalid existing entry is reported and falls
back to the overlay default only if that default is available. The implementation
pair remains gpt-6-astra / medium regardless of budget, difficulty, speed or a
conflicting stored entry. A budget choice affects only other roles. Explain this
constraint when presenting the table. Persist only choices the user requested
or accepted. Preserve unrelated settings; do not modify config.toml or Cursor
configuration. Confirm the saved values and their scope. A configuration file
does not prove a model switch; dispatch must supply the validated pair.

The optional verification-skill and formal-verification-skill offers from the
original remain optional and use the bundled original procedures if accepted.
