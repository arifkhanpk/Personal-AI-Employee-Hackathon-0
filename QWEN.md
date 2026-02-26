# Personal AI Employee Hackathon - Project Context

## Project Overview

This is a **hackathon project** for building a "Personal AI Employee" (Digital FTE - Full-Time Equivalent) - an autonomous AI agent that manages personal and business affairs 24/7. The system uses **Claude Code** as the reasoning engine and **Obsidian** as the local knowledge base/dashboard.

**Key Concept:** Create an AI employee that works 168 hours/week (vs human 40 hours) at 85-90% cost reduction, with proactive capabilities like the "Monday Morning CEO Briefing" that autonomously audits transactions and reports business metrics.

## Architecture

The system follows a **Perception → Reasoning → Action** pattern:

```
External Sources (Gmail, WhatsApp, Bank APIs, Files)
       ↓
Perception Layer (Python Watcher Scripts)
       ↓
Obsidian Vault (Local Markdown - Memory/GUI)
       ↓
Reasoning Layer (Claude Code)
       ↓
Action Layer (MCP Servers) → External Actions
```

### Core Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| **Watchers** | Monitor external sources for triggers | Python scripts (Gmail API, Playwright for WhatsApp) |
| **Obsidian Vault** | Long-term memory, dashboard, state management | Local Markdown files |
| **Claude Code** | Reasoning engine, task planning | CLI-based AI agent |
| **MCP Servers** | External action execution | Node.js/Python (Email, Browser, Payment) |
| **Orchestrator** | Scheduling, folder watching, process management | Python |
| **Watchdog** | Health monitoring, auto-restart failed processes | Python |

### Folder Structure

```
Vault/
├── Inbox/              # New items to process
├── Needs_Action/       # Items requiring attention
├── Plans/              # Generated action plans
├── Pending_Approval/   # Awaiting human approval
├── Approved/           # Approved actions ready to execute
├── Rejected/           # Declined actions
├── Done/               # Completed tasks
├── Logs/               # Audit logs (YYYY-MM-DD.json)
├── Dashboard.md        # Real-time status summary
├── Company_Handbook.md # Rules of engagement
└── Business_Goals.md   # Objectives and metrics
```

## Available Skills

### browsing-with-playwright

Browser automation via Playwright MCP for web interactions.

**Start Server:**
```bash
bash .qwen/skills/browsing-with-playwright/scripts/start-server.sh
```

**Stop Server:**
```bash
bash .qwen/skills/browsing-with-playwright/scripts/stop-server.sh
```

**Verify:**
```bash
python3 .qwen/skills/browsing-with-playwright/scripts/verify.py
```

**Key Operations:**
- Navigate: `browser_navigate`
- Snapshot: `browser_snapshot` (accessibility tree)
- Interact: `browser_click`, `browser_type`, `browser_fill_form`
- Screenshot: `browser_take_screenshot`
- Execute JS: `browser_evaluate`
- Complex workflows: `browser_run_code`

See `.qwen/skills/browsing-with-playwright/SKILL.md` for full documentation.

## Development Patterns

### Human-in-the-Loop (HITL)

For sensitive actions (payments, emails to new contacts), Claude writes an approval request file instead of acting directly:

```markdown
---
type: approval_request
action: payment
amount: 500.00
recipient: Client A
status: pending
---

## To Approve
Move this file to /Approved folder.

## To Reject
Move this file to /Rejected folder.
```

### Ralph Wiggum Loop (Persistence)

A Stop hook pattern that keeps Claude working until tasks are complete by intercepting exit attempts and re-injecting prompts when tasks remain unfinished.

### Watcher Pattern

Lightweight Python scripts that continuously monitor external sources:

```python
# Base pattern
class BaseWatcher:
    def run(self):
        while True:
            items = self.check_for_updates()
            for item in items:
                self.create_action_file(item)
            time.sleep(check_interval)
```

## Security Principles

1. **Never store credentials in vault** - Use environment variables or secrets manager
2. **Dry-run mode** - All actions support `--dry-run` flag
3. **Audit logging** - Every action logged to `/Vault/Logs/`
4. **Permission boundaries** - Auto-approve only low-risk actions
5. **Local-first** - Keep sensitive data on local machine

## Key Files

| File | Purpose |
|------|---------|
| `Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md` | Complete hackathon blueprint, architecture docs, templates |
| `skills-lock.json` | Installed skill tracking |
| `.qwen/skills/browsing-with-playwright/SKILL.md` | Browser automation skill documentation |
| `.qwen/skills/browsing-with-playwright/references/playwright-tools.md` | Playwright MCP tool reference |

## Hackathon Tiers

| Tier | Requirements | Time |
|------|--------------|------|
| **Bronze** | Obsidian dashboard, 1 watcher, Claude integration | 8-12 hours |
| **Silver** | 2+ watchers, MCP server, HITL workflow, scheduling | 20-30 hours |
| **Gold** | Full integration, Odoo accounting, Ralph loop, audit logging | 40+ hours |
| **Platinum** | Cloud deployment, work-zone specialization, 24/7 operation | 60+ hours |

## Resources

- **Wednesday Research Meetings:** Wed 10:00 PM PKT on Zoom (starting Jan 7, 2026)
- **Learning Path:** See hackathon document for prerequisites and core learning resources
- **Submission:** [Google Form](https://forms.gle/JR9T1SJq5rmQyGkGA)

## Judging Criteria

| Criterion | Weight |
|-----------|--------|
| Functionality | 30% |
| Innovation | 25% |
| Practicality | 20% |
| Security | 15% |
| Documentation | 10% |
