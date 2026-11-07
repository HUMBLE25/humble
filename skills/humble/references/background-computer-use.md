# Background Windows verification

Read this when `$humble-computer-use`, the router, or a selected playbook needs Windows UI verification. Prefer Cua Driver for the UI portion when its installed runtime supports the task. This is a Humble runtime adaptation; the retained personal original remains the source of general workflow guidance. Project-specific acceptance criteria come from the working project.

## Select the runtime

- Discover an existing Cua MCP connection or `cua-driver` executable. Check the actual binary/service version, `doctor`, and the advertised schemas for the tools needed. Read the installed Cua skill/platform guide when available. Do not assume the online main-branch guide matches the installed binary.
- Cua Driver is external software, not installed by `npx skills`. A missing executable is a setup gap; use its official installation instructions within the user's authorized scope. Do not guess an old machine-specific path, silently install a service, register autostart, or alter permission profiles to make a test pass.
- Prefer an existing supported connection. If starting a trial daemon, use a distinct endpoint and track ownership. On Windows, a CLI `--socket` endpoint is a named pipe such as `\\.\pipe\humble-ui-trial`, not a bare label. Do not stop another task's daemon.
- Use explicit `delivery_mode:"background"` on input calls. For `run_steps`, keep `foreground_fallback:false`; propagate a stable session label where supported. Do not activate the target or restore a minimized window as hidden preparation.
- This replaces the personal original's Sky-only initialization and mandatory activation for the Cua path. Do not initialize Sky solely to use Cua. Direct `$humble-computer-use` and router invocation use this same adaptation.
- If Cua is unavailable or background delivery fails, report the affected capability. A foreground Computer Use path may be used only if the user's scope permits taking control. When uninterrupted computer use is required, keep that step blocked and continue independent work. Never silently fall back to foreground delivery.

## Observe, act, verify

1. Select the exact returned PID and window ID, inspect the current draft/dialog, and preserve existing user work. Capture only the target needed for the test.
2. Read the window and use its fresh element tokens. Prefer semantic controls for background interaction. Pixel actions require a valid screenshot of the same target and are not guaranteed to work behind other windows.
3. For text replacement, inspect the existing value first; use an advertised value-write or element-addressed text tool. A successful call or immediate value echo is not proof of rendered text. Reobserve the screenshot and resulting UI state before submitting.
4. When an upload, menu or modal appears, rediscover windows. A dialog can belong to a different process even though its controls appear in the parent's accessibility tree. Do not filter discovery only to the parent's PID. Match the requested app/dialog, then capture that exact dialog and act using its own PID, window ID and tokens. Do not guess handles or select an ambiguous candidate.
5. If input is refused or appears ineffective, observe before retrying. In the observed Windows file picker, `set_value` treated an Edit as a drop-down; `type_text` with a fresh element token on the actual dialog worked. Treat this as a recovery candidate, not a guarantee for every host. Bound retries to one fresh-target attempt per plausible supported route; stop repeated identical failures.
6. A call can return before the UI has updated. Confirm the expected change on a later observation rather than immediately replaying the action. Never blindly repeat file upload, submission, or another action with an unknown outcome. An `ok` response to Cancel does not prove the dialog closed.
7. Before submission, verify the intended fixture is attached and the prompt is correct. Confirm completion from the actual response/application state. Use synthetic, non-sensitive fixtures where the task permits; do not broaden external transmission beyond the user's requested test.

## Evidence and completion

Before testing, map acceptance criteria to observations. Keep UI input, attachment, response, tested build/version, and product-specific protection assertions separate. A returned verification code demonstrates that narrow app flow; it does not prove masking, network-byte integrity or absence of an earlier transmission.

For a noninterference claim, observe foreground-window identity and physical pointer behavior during actions and delayed UI changes. Optional clipboard change counters detect some interference but do not prove all formats preserved. Do not collect the user's typed content or clipboard contents merely to test coexistence. Record sampling gaps, unknown foreground values and whether the user actually exercised another app. Distinguish automated observations from user feedback; never infer a flawless typing experience from the final task result alone.

Record actual runtime version, selected input route, checks/results, evidence paths and untested conditions. Report pass, failure, environment block, not run or insufficient evidence per acceptance criterion. End the owned session and stop only a daemon started for this trial; leave the user's apps and data intact.

## Observed scope

A local Cua Driver 0.38.0 trial on 2026-11-06 completed Classic prompt entry, a synthetic text-file attachment, submission and response verification using background calls. Separate-process dialog targeting was necessary. Foreground sampling did not observe the target taking focus, but included unknown samples and was not continuous from the beginning. Human noninterference feedback was not received. PNG uploads, IME, locked/minimized desktops, elevated windows, long runs and product protection were not established by this trial. Recheck capabilities on other versions and machines.

Official references: [Cua quickstart](https://cua.ai/docs/cua-driver/quickstart), [runtime mechanisms](https://cua.ai/docs/cua-driver/concepts/how-cua-driver-works), [Windows guide](https://github.com/trycua/cua/blob/main/libs/cua-driver/rust/Skills/cua-driver/WINDOWS.md).
