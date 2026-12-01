---
name: codex-agent-orchestrator
description: Routes Codex tasks by effort, delegates independent work in parallel, and gathers results for validation and review. Saves model and reasoning preferences per phase and resumes long tasks from a local record. Use when invoked as $codex-agent-orchestrator or when the user requests this model split.
metadata:
  version: "1.5"
---

# Codex Agent Orchestrator

[Español](references/skill.es.md) · [Workflow diagram](references/workflow.md)

The default main chat is GPT-6.2 Astra High. It plans, coordinates and decides acceptance. The user selects the main chat's model and effort in Codex. Report the effective coordinator when it differs from the default and is known. Delegate planning or review when its resolved pair differs from the active chat. Reuse the delegated agent for both phases when the settings match. Follow the user's chosen routing and evals.

At the start of a task or resumption, check once for personal [model preferences](references/preferences.md). If the preference file exists, read it with `scripts/preferences.py show`. Resolve each phase in this order: explicit task instruction, saved preference, default. Save preferences only when requested. Use the same guide to show or reset settings.

For long tasks that may continue in another chat, maintain one [task record](references/task-record.md). Checkpoint each completed phase and any blocker. To resume, open the record first, verify the checkout and applicable evidence, and continue at the recorded next step. Include the record path when handing off or delivering.

## Intake and routing

Identify the deliverable, sources, scope and evidence of completion. Reuse available context. Ask for information when it materially affects the result and cannot be verified.

| Work | Default model | Optional default profile |
|---|---|---|
| Locate references, extract facts or classify using given rules | GPT-6 Luna High | `orchestrator_reader` |
| Bounded edits, documentation or known checks | GPT-6.2 Sol Medium | `orchestrator_routine` |
| Planning, coordination and acceptance | GPT-6.2 Astra High | `orchestrator_planner_reviewer` for delegated planning or review |
| Implementation, scoped fixes, documentation and evals | GPT-6.2 Sol Medium | `orchestrator_implementer` |
| Persistent implementation blocker | GPT-6.2 Sol High | `orchestrator_escalation` |

Use the shortest route that fulfils the task. Keep small or coupled work with one worker, or use the main chat when its settings match. Escalate to planning if a design decision changes the outcome or scope. When independent parts justify parallel work, [delegate them together](references/workflow.md#parallel-work).

Pass the goal, scope, checkout and relevant references to each agent. Hand off decisions, results and evidence paths. Wait for agents with event notifications or blocking waits. On a timeout without new information, resume waiting. Repeat checks at the coordinator level only when independence is required, decisive evidence is missing or results conflict.

## One-level parallel delegation

Only the main chat starts agents. Include that limit in every assignment and ask each worker to deliver evidence from its own thread. Start the independent agents before waiting for any result. Assign each one a deliverable and an exclusive write scope. Run work that shares writable files or depends on another result in order. Respect available agent slots and use the smallest group that pays off.

Collect every required result, resolve overlaps and assemble one candidate. Run the common evals against that candidate before sending its diff and evidence to the reviewer. Handle a missing result, unresolved conflict or failed required eval as pending work or a blocker.

## Escalation

Send a material blocker or review finding to the responsible implementer for one focused retry at the same effort. If the same implementation blocker persists with a reproducible failure, the coordinator transfers only that scope from Sol Medium to a direct Sol High agent. Stop the previous owner from writing before the handoff. Pass the current diff, reproduction, previous attempt and acceptance criteria. Keep other assignments with their current owners and rerun affected evals on the integrated candidate.

Resolve missing permissions, environmental prerequisites and dependencies at the coordinator level. Send contract changes back to planning. If Sol High still needs an external decision or remains blocked, report the specific blocker and evidence. Follow any escalation policy the user specifies.

## Plan, implement and review

1. **Plan.** Use the main chat when its confirmed settings match, or delegate planning. Define regressions before production edits. Include the entry point, reproducer, observable result, nearby behavior to retain and relevant side effects.
2. **Implement and test.** Give the specification to the implementer or split it into independent assignments. Write regression tests, verify reproduction on the baseline where practical, and implement. Verify eval imports or execution point to the intended checkout. Preserve existing assertions when adjusting fixtures for the same contract. After integration, assign documentation and shared evals once, reusing an existing worker when the phase settings match. Record commands, baseline and candidate results, touched files and open issues. Generate derived files from final inputs.
3. **Review and deliver.** Reuse the planner when review settings match. The reviewer checks the combined diff, negative and adjacent cases, and eval evidence against the spec and returns an explicit verdict. Send findings to the worker responsible for each affected scope. Repeat affected evals on the updated combined candidate. Return contract changes to the planner. Deliver an accepted result or the specific blocker.

Use a named profile when its model and effort match the resolved pair. Otherwise use a subagent with explicit model and effort settings. Confirm effective settings and report any blocker before substituting a model.

## Documentation and handoff

Pass the effective date and its source to the documentation owner. Use the specified project milestone date, or the user's local date and time zone for today's entries. Verify affected notes, changelogs and metadata against that source before regenerating derived files. Preserve historical dates and report the checked date and files.

At handoff, report the outcome, verdict, evidence and remaining work. Publish to external services within the authorized scope. When measuring consumption, include the coordinator and all subagents and distinguish estimates from charges.
