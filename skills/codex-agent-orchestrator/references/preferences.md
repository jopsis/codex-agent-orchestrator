# Model and reasoning preferences

[Español](preferences.es.md)

## Prompts

> $codex-agent-orchestrator Save Sol 6.2 Ultra for planning and review.

> $codex-agent-orchestrator Show my model settings.

> $codex-agent-orchestrator Reset the review phase to its default.

To reset every phase, ask to restore all defaults. Give one-off overrides in the task prompt. Saved preferences apply to future tasks and take precedence over release defaults. Select the main chat's model and effort in Codex. The 1.5 workflow expects GPT-6.2 Astra High to coordinate and uses the active chat for planning and review when their settings match.

## Phase keys and defaults

| Phase | Key | Default |
|---|---|---|
| Read-only extraction | `extraction` | `gpt-6-luna` · `high` |
| Bounded work | `routine` | `gpt-6.2-sol` · `medium` |
| Planning | `planning` | `gpt-6.2-astra` · `high` |
| Implementation and first correction | `implementation` | `gpt-6.2-sol` · `medium` |
| Documentation in the full workflow | `documentation` | Inherits effective implementation settings |
| Evals in the full workflow | `evals` | Inherits effective implementation settings |
| Review and acceptance | `review` | `gpt-6.2-astra` · `high` |

Use the task instruction first, then the saved setting, then the default. If a preference changes only one field, take the other from the effective pair for that phase. Check which combinations the client offers. If a combination cannot be launched, report the phase, model and reasoning effort.

The default escalation transfers a single blocked scope from Sol Medium to Sol High after one focused retry. The saved implementation preference continues to apply to future assignments. [Escalation rules](../SKILL.md#escalation).

## Save and apply

The [preferences helper](../scripts/preferences.py) reads and writes personal settings. Resolve its path relative to the installed skill. These commands illustrate the workflow on macOS and Linux. Use `py -3` on Windows if needed.

```sh
preferences_script="$HOME/.agents/skills/codex-agent-orchestrator/scripts/preferences.py"
python3 "$preferences_script" set planning gpt-6.2-sol ultra review gpt-6.2-sol ultra
python3 "$preferences_script" show
python3 "$preferences_script" reset review
```

`set` accepts several phase/model/effort triples in one operation. `reset` accepts specific phase keys or resets every phase when passed alone. `show` returns the saved values. For a chat summary, combine the results with the default table and identify phases that inherit implementation. Re-read saved settings before confirming a write.

Preferences are stored in `$CODEX_HOME/codex-agent-orchestrator/preferences.json`. If `CODEX_HOME` is unset, they are stored under `~/.codex`. To bring preferences from a separate JSON file, run `python3 "$preferences_script" import "/path/to/preferences.json"`. The command keeps any settings already saved for the same phase.

### Delegate with the resolved settings

- Reuse a named agent profile only when it matches the resolved model and effort. For custom settings, launch a subagent with explicit `model` and `reasoning_effort`, the phase responsibilities, and the minimum context needed. Start a fresh context if the launcher requires it for overrides.
- Assign shared documentation and evals once after combining parallel changes. Reuse an implementation worker when settings match, or use the agent configured for that phase. Give the writer the effective date and the evaluator the checkout, suite and verification criterion. Implementers write regressions and fix their scopes. The evaluator runs baseline reproducers where practical and checks the combined candidate.
- Share the planning agent for review when the settings match. A separate reviewer receives the specification, diff and evidence. On resumption, apply the effective settings to pending work and preserve valid evidence.
