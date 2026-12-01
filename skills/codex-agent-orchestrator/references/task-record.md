# Task record

[Español](task-record.es.md)

Use one Markdown record per task when work may span chats, has milestones or needs a checkpoint. Reuse an existing project record with the same purpose. Otherwise use `.codex-agent-orchestrator/<id>.md` in a persistent, writable workspace. Prefer a location outside the implementation worktree when available. Keep the record local unless the user asks to version or share it.

Create the record once the scope and checkout are known. Checkpoint each completed phase and any blocker or finding. Record the last completed phase and the next action. Include the baseline, tested candidate and relevant evidence paths. For an uncommitted candidate, record a repeatable fingerprint of the tracked diff and relevant untracked files if the evidence will be reused. Keep full logs and credentials in their authorized locations.

For parallel work, record each assignment, its owner, effective settings and checkout, the result and whether it is integrated. If an assignment escalates, record the remaining blocker, the focused retry and the new owner. When resuming, reuse completed results that still apply and pick up missing work or combined checks.

## Resume

1. Open the supplied record. If given only an ID, look in the project workspace. Ask for the path if several match.
2. Verify the repository, worktree and candidate against the record. When inputs changed, identify affected checks and repeat those. Preserve existing local edits.
3. Resume from the pending step. Reuse applicable specifications, evals and verdicts. If a correction is pending, return it to the implementer, repeat affected evals and send the new evidence for review. In a new chat, open the required roles with effective settings and the recorded criteria. If only delivery remains and acceptance is still valid, deliver.
4. Update the same record and report its path.

## Template

```markdown
# <ID> — <title>

- Goal and authorized scope:
- Repository and worktree:
- Baseline commit:
- Branch, HEAD and tested working tree state:
- Updated date and effective documentation date, if relevant:
- Last completed phase:
- Next step or blocker:

## Specification

- Acceptance criteria and regressions:

## Evidence

- Changes and paths:
- Evals, commands, results and tested candidate:
- Review verdict and findings, if applicable:

## Decisions and open items

- Parallel assignments and integration status, if applicable:
-
```
