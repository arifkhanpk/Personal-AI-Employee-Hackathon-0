# AI Employee Vault - Bronze Tier

A local-first, agent-driven personal AI employee built with Claude Code and Obsidian.

## Overview

This is your **Personal AI Employee** - an autonomous agent that manages personal and business affairs 24/7. It uses:

- **Claude Code** as the reasoning engine
- **Obsidian** as the dashboard and long-term memory
- **Python Watchers** to monitor for new tasks
- **Human-in-the-Loop** for safe, approved actions

## Bronze Tier Deliverables

✅ Obsidian vault with `Dashboard.md` and `Company_Handbook.md`
✅ One working Watcher script (File System Monitoring)
✅ Claude Code integration for reading/writing to the vault
✅ Basic folder structure: `/Inbox`, `/Needs_Action`, `/Done`
✅ Agent skill for processing tasks

---

## Quick Start

### 1. Install Dependencies

```bash
# Navigate to scripts folder
cd AI_Employee_Vault/scripts

# Install Python dependencies
pip install -r requirements.txt
```

### 2. Verify Prerequisites

```bash
# Check Claude Code is installed
claude --version

# If not installed:
npm install -g @anthropic/claude-code
```

### 3. Start the File System Watcher

```bash
# From the scripts folder
python filesystem_watcher.py

# Or specify custom paths
python filesystem_watcher.py /path/to/vault /path/to/drop_folder
```

### 4. Run the Orchestrator

In a new terminal:

```bash
# Single processing cycle
python orchestrator.py

# Or continuous mode (checks every 60 seconds)
python orchestrator.py --continuous 60
```

### 5. Test the System

```bash
# Drop a test file
echo "Test content" > /path/to/vault/Drop/test_file.txt

# The watcher will detect it and create an action file
# The orchestrator will trigger Claude to process it
```

---

## Folder Structure

```
AI_Employee_Vault/
├── Dashboard.md              # Real-time status dashboard
├── Company_Handbook.md       # Rules and operating procedures
├── Business_Goals.md         # Your objectives and metrics
├── Inbox/                    # Raw incoming items
├── Needs_Action/             # Items requiring processing
├── Plans/                    # Action plans created by Claude
├── Pending_Approval/         # Awaiting human decision
├── Approved/                 # Approved actions ready to execute
├── Rejected/                 # Declined actions
├── Done/                     # Completed tasks
├── Logs/                     # Audit logs and system logs
├── Drop/                     # (Bronze) Drop folder for file monitoring
└── scripts/
    ├── base_watcher.py       # Base class for all watchers
    ├── filesystem_watcher.py # File system monitoring (Bronze)
    ├── orchestrator.py       # Main processing trigger
    └── requirements.txt      # Python dependencies
```

---

## How It Works

### Architecture

```
┌─────────────────┐
│  File Dropped   │
│  in /Drop       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ File System     │
│ Watcher         │
│ (Python)        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Creates .md in  │
│ /Needs_Action   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Orchestrator    │
│ Triggers Claude │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Claude Code     │
│ Processes Item  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Move to /Done   │
│ Update Dashboard│
└─────────────────┘
```

### Processing Flow

1. **Drop a file** into the `/Drop` folder
2. **File System Watcher** detects the new file
3. **Action file created** in `/Needs_Action` with metadata
4. **Orchestrator** triggers Claude Code
5. **Claude reads** the Company Handbook for rules
6. **Claude processes** the item:
   - Simple tasks → Execute directly
   - Complex tasks → Create plan in `/Plans`
   - Sensitive actions → Create approval request in `/Pending_Approval`
7. **Item moved** to `/Done` when complete
8. **Dashboard updated** with current status

---

## Usage Examples

### Example 1: Process a Document

```bash
# Drop a PDF for processing
cp invoice.pdf AI_Employee_Vault/Drop/

# Watcher creates: FILE_invoice_20260226_120000.md in Needs_Action
# Claude will:
#   1. Read the invoice
#   2. Extract key information
#   3. Create approval request if payment needed
#   4. File appropriately
```

### Example 2: Manual Processing

```bash
# Create a task manually
cat > AI_Employee_Vault/Needs_Action/TASK_review_document.md << EOF
---
type: task
priority: high
created: 2026-02-26T12:00:00Z
---

# Task: Review Document

Please review the attached document and summarize key points.

## Action Required
- Read document
- Create summary
- Flag any action items
EOF

# Run orchestrator to trigger Claude
python orchestrator.py
```

### Example 3: Check Status

```bash
# View dashboard
cat AI_Employee_Vault/Dashboard.md

# Check pending items
ls AI_Employee_Vault/Needs_Action/

# View logs
cat AI_Employee_Vault/Logs/orchestrator_2026-02-26.log
```

---

## Configuration

### Company Handbook

Edit `Company_Handbook.md` to customize:

- **Approval thresholds** - What actions need your approval
- **Communication style** - How the AI should respond
- **File organization** - Where different file types go
- **Operating hours** - When to process vs. wait

### Business Goals

Edit `Business_Goals.md` to set:

- Revenue targets
- Key metrics to track
- Active projects
- Subscription audit rules

---

## Commands Reference

### Watcher Commands

```bash
# Start file system watcher
python filesystem_watcher.py

# Start with custom drop folder
python filesystem_watcher.py /path/to/vault /path/to/custom/drop

# Stop watcher
# Press Ctrl+C in the terminal
```

### Orchestrator Commands

```bash
# Single processing cycle
python orchestrator.py

# Continuous mode (check every 60 seconds)
python orchestrator.py --continuous

# Custom interval (check every 30 seconds)
python orchestrator.py --continuous 30

# Custom vault path
python orchestrator.py /path/to/vault
```

### Claude Code Direct

```bash
# Navigate to vault
cd AI_Employee_Vault

# Process specific folder
claude "Process all files in Needs_Action folder"

# Generate weekly report
claude "Read Business_Goals.md and create a weekly progress report"
```

---

## Troubleshooting

### Claude Code Not Found

```bash
# Install Claude Code
npm install -g @anthropic/claude-code

# Verify installation
claude --version
```

### Watcher Not Detecting Files

```bash
# Check if drop folder exists
ls AI_Employee_Vault/Drop/

# Check watcher logs
cat AI_Employee_Vault/Logs/watcher_2026-02-26.log

# Restart watcher with verbose logging
python filesystem_watcher.py 2>&1 | tee watcher_debug.log
```

### Orchestrator Not Triggering Claude

```bash
# Check orchestrator logs
cat AI_Employee_Vault/Logs/orchestrator_2026-02-26.log

# Test Claude directly
cd AI_Employee_Vault && claude "Hello, are you working?"

# Check file permissions
ls -la AI_Employee_Vault/Needs_Action/
```

### Files Not Moving to Done

Check the `Company_Handbook.md` to ensure the action is auto-approved. If it requires approval, move the approval file from `/Pending_Approval` to `/Approved`.

---

## Security Notes

⚠️ **Important Security Practices:**

1. **Never commit credentials** - Keep `.env` files out of version control
2. **Review approval requests** - Always check before approving actions
3. **Monitor logs regularly** - Check `/Logs` for unexpected activity
4. **Set appropriate thresholds** - Lower approval limits for sensitive actions
5. **Use local-first architecture** - Keep sensitive data on your machine

---

## Next Steps (Silver Tier)

After mastering Bronze tier, consider adding:

- [ ] Gmail Watcher for email monitoring
- [ ] WhatsApp Watcher for message monitoring
- [ ] MCP Server for sending emails
- [ ] Scheduled operations (cron/Task Scheduler)
- [ ] Human-in-the-loop approval workflow
- [ ] LinkedIn auto-posting for business

---

## Resources

- [Hackathon Document](../Personal%20AI%20Employee%20Hackathon%200_%20Building%20Autonomous%20FTEs%20in%202026.md)
- [Claude Code Documentation](https://claude.com/product/claude-code)
- [Obsidian Documentation](https://help.obsidian.md/)
- [Agent Skills Documentation](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)

---

## Support

For issues or questions:
1. Check the logs in `/Logs` folder
2. Review `Company_Handbook.md` for operating rules
3. Consult the hackathon document
4. Join Wednesday Research Meetings (10:00 PM PKT on Zoom)

---

*AI Employee v0.1 - Bronze Tier*
