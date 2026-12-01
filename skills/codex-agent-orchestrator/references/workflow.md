# Workflow

[Español](workflow.es.md)

The diagram shows the default routing. [Model preferences](preferences.md) can assign a different model and reasoning effort to each phase.

```mermaid
flowchart TD
    Task(["Task"]) --> Intake{"Astra High<br/>Intake and routing"}
    Intake -->|Read-only extraction| Read["Luna High<br/>Locate and extract"]
    Intake -->|Bounded work| Routine["Sol Medium<br/>Edit, document or check"]
    Intake -->|Open design decision| Plan["Astra High<br/>Define scope and regressions"]
    Read --> Deliver(["Coordinator delivers"])
    Routine --> Deliver
    Plan -->|Specification| Split{"Independent workstreams?"}
    Split -->|Coupled or small| Single["One Sol Medium worker"]
    Split -->|Yes| WorkA["Sol Medium<br/>Owned scope A"]
    Split -->|Yes| WorkB["Sol Medium<br/>Owned scope B"]
    Single --> Join["Coordinator assembles candidate<br/>Run shared evals once"]
    WorkA --> Join
    WorkB --> Join
    Join -->|Combined diff and evidence| Review["Astra High<br/>Review and decide acceptance"]
    Review -->|Finding| Fix["Focused retry by the same worker"]
    WorkA -.->|Blocker| Fix
    WorkB -.->|Blocker| Fix
    Single -.->|Blocker| Fix
    Fix -->|Resolved| Join
    Fix -->|Same blocker persists| High["Sol High takes over the affected scope"]
    High -->|Resolved| Join
    High -->|Blocked| Deliver
    Review -.->|Contract change| Plan
    Review -->|Accepted or blocked| Deliver
```

The coordinator shares decisions and evidence paths and waits for agent results. When the task spans chats, it records the next step after every completed phase. [Task record template](task-record.md).

## Parallel work

1. Split work after the necessary decisions are made. Independent source reviews can run together. Implementation can run in parallel when each worker can deliver without another worker's output and the write scopes are disjoint. Keep shared files, generated outputs and tests that mutate shared state with a single owner or schedule them in order.
2. The coordinator assigns a result, owned files, checkout and local checks to each worker. Use a shared checkout only for safe, disjoint writes. Use separate worktrees from the same baseline when edits or checks need isolation. Start the workers before waiting and tell each one the delegation stays at one level. Available slots and the cost of coordination determine how many to launch.
3. Each worker returns its diff or artifact path, checks and blockers. If a dependency or scope collision appears, the worker reports it and stops writing the affected files. The coordinator resolves the dependency or schedules the work in order.
4. Gather the required results and assemble the authorized combined checkout. Assign shared documentation and evals once. Review the integrated diff and the results from that checkout. Return a finding to the same worker for a focused retry. When the same reproducible implementation blocker persists, hand the affected scope to Sol High after stopping the previous owner's writes. Rerun affected checks on the combined candidate.

For dated documentation, the coordinator supplies the effective date and its source. The documentation owner verifies the date across applicable notes, changelogs and metadata before regenerating derived files.
