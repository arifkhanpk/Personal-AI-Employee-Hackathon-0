---
name: process-needs-action
description: |
  Process items in the Needs_Action folder. Read pending files, determine
  required actions, create plans for complex tasks, execute simple file
  operations, and move completed items to Done folder.
---

# Process Needs Action Folder

This skill processes all pending items in the `/Needs_Action` folder.

## Workflow

### 1. Read Company Handbook First

Before processing any items, read the `Company_Handbook.md` to understand:
- Approval thresholds
- Action categories (auto-approve vs requires approval)
- File naming conventions
- Security protocols

### 2. Process Each Pending Item

For each file in `/Needs_Action`:

```
1. Read the file content and frontmatter
2. Determine the item type and required actions
3. Check Company Handbook for approval requirements
4. Execute or plan accordingly
```

### 3. Action Decision Tree

```
Item Type → Check Handbook → Auto-approve? → Execute → Move to /Done
                              ↓
                          Requires Approval → Create approval file in /Pending_Approval
                              ↓
                          Complex Task → Create plan in /Plans
```

## Processing Templates

### For File Drops

When processing a `type: file_drop` item:

1. **Read the file** to understand what was dropped
2. **Categorize** based on content/extension:
   - `.pdf`, `.doc`, `.docx` → Documents
   - `.xlsx`, `.csv` → Data/Spreadsheets
   - `.jpg`, `.png` → Images
   - `.txt`, `.md` → Text files
3. **Extract actionable items** if any
4. **Suggest organization** (which folder it should go to)
5. **Move to Done** after processing

### For Email Items

When processing a `type: email` item:

1. **Check sender** against known contacts
2. **Analyze urgency** (subject line, keywords)
3. **Determine response type**:
   - Simple acknowledgment → Draft response
   - Complex request → Create plan
   - Requires human input → Flag for review
4. **Create approval file** if sending required

### For General Tasks

When processing a `type: task` or `type: general` item:

1. **Break down into subtasks**
2. **Estimate effort** (quick < 5 min, medium < 30 min, long > 30 min)
3. **Create plan file** for medium/long tasks
4. **Execute quick tasks** immediately

## Output Format

### Plan File Template

```markdown
---
created: 2026-02-26T12:00:00Z
status: in_progress
source: FILE_original_name.md
type: plan
---

# Plan: [Task Name]

## Objective
[Clear statement of what needs to be accomplished]

## Steps
- [ ] Step 1: Description
- [ ] Step 2: Description
- [ ] Step 3: Description

## Approval Required
[ ] Yes - See /Pending_Approval/[file]
[ ] No

## Notes
[Any relevant notes or context]
```

### Approval Request Template

```markdown
---
type: approval_request
action: [action_type]
created: 2026-02-26T12:00:00Z
status: pending
expires: 2026-02-27T12:00:00Z
---

# Approval Required: [Action Description]

## Details
- **Action:** [What will be done]
- **Reason:** [Why this is needed]
- **Impact:** [What will change]

## To Approve
Move this file to `/Approved` folder.

## To Reject
Move this file to `/Rejected` folder with a note explaining why.
```

## Completion Checklist

After processing all items:

- [ ] All pending items have been addressed
- [ ] Plans created for complex tasks
- [ ] Approval requests created where needed
- [ ] Completed items moved to `/Done`
- [ ] Dashboard.md updated
- [ ] Activity logged

## Example Claude Code Session

```bash
# Navigate to vault
cd /path/to/AI_Employee_Vault

# Start Claude with processing prompt
claude "Process all files in Needs_Action folder following Company_Handbook rules"
```

## Error Handling

If you encounter:
- **Corrupted file:** Move to `/Logs/Quarantine` and log the error
- **Missing context:** Create a note asking for human clarification
- **Ambiguous request:** Flag for human review in `/Pending_Approval`
- **Permission denied:** Log the error and skip the file

## Best Practices

1. **Always log actions** - Write to the log file
2. **Be conservative** - When in doubt, ask for approval
3. **Update Dashboard** - Keep the status current
4. **Clean up** - Move processed items to appropriate folders
5. **Document decisions** - Add notes explaining your reasoning
