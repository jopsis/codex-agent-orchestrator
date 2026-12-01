# Codex Agent Orchestrator

[Español](README.es.md)

**Version 1.5**

A Codex skill for routing work by complexity, defining regressions before implementation, and reviewing the result against evidence. Set the model and reasoning effort for each phase and resume long tasks from a single local record.

## Install

Use Codex with subagents enabled and Python 3.8 or later. Each assigned model and reasoning effort must be available in your Codex client. [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agents).

### Ask Codex to install

```text
Install Codex Agent Orchestrator 1.5 from https://github.com/jopsis/codex-agent-orchestrator/releases/tag/v1.5. Download and extract the attached ZIP, run python3 install.py from the extracted folder, and verify the installation.
```

### Install manually

Extract the versioned ZIP or clone the tagged source. [Download the 1.5 ZIP](https://github.com/jopsis/codex-agent-orchestrator/releases/download/v1.5/codex-agent-orchestrator-1.5.zip).

```sh
git clone --branch v1.5 https://github.com/jopsis/codex-agent-orchestrator.git
cd codex-agent-orchestrator
```

From the extracted or cloned folder, run:

```sh
python3 install.py
```

On Windows, run `py -3 install.py`. The installer copies the skill to `~/.agents/skills/codex-agent-orchestrator/` and adds missing optional profiles under `$CODEX_HOME/agents/` or `~/.codex/agents/`. Start a new Codex chat after installing. If Codex does not show the skill, reopen the client. [Skill discovery](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).

## Use

Select **GPT-6.2 Astra** with **High** reasoning in Codex for the main chat. The following command opens a CLI chat with those settings.

```sh
codex -m gpt-6.2-astra -c 'model_reasoning_effort="high"'
```

Copy the prompt below and replace the placeholder with your task. It uses the installed skill's defaults for this task and keeps your saved preferences.

```text
$codex-agent-orchestrator Plan, implement and validate this task using the default routing.

[Describe the task]
```

> $codex-agent-orchestrator Save Sol 6.2 Ultra for planning and review.

> $codex-agent-orchestrator Resume the task from [record path].

Astra High plans, coordinates and decides acceptance. Sol Medium implements, documents and runs evals. The coordinator starts direct Sol Medium agents in parallel when their write scopes are independent. If the same reproducible implementation blocker survives one focused retry, Sol High takes over that scope. The coordinator combines the results and runs shared evals on the integrated candidate before review. Small or dependent work runs in order.

[Workflow diagram](skills/codex-agent-orchestrator/references/workflow.md) · [Model preferences](skills/codex-agent-orchestrator/references/preferences.md) · [Task record template](skills/codex-agent-orchestrator/references/task-record.md).

## Update and keep preferences

### Ask Codex to update

```text
Update Codex Agent Orchestrator to 1.5 from https://github.com/jopsis/codex-agent-orchestrator/releases/tag/v1.5. Run the installer from the release ZIP and verify that my preferences, custom profiles and task records are preserved.
```

### Update manually

For a ZIP installation, extract the newer versioned ZIP and run `install.py` from it. For a Git installation, fetch tags, switch to the release tag you want and run the same installer. This example selects 1.5.

```sh
git fetch origin --tags
git switch --detach v1.5
python3 install.py
```

The installer replaces the managed skill directory, updates unchanged stock profiles from earlier versions, and preserves customized profiles. Save any edits you made directly inside the skill directory before updating. Personal model preferences take precedence over the release defaults. To restore defaults for future tasks, ask the skill to reset the relevant phase preferences. Task records stay in your workspace. [Preference paths and commands](skills/codex-agent-orchestrator/references/preferences.md).

[MIT license](LICENSE).
