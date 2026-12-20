# Context Engineering

**Trigger:** An agent task with incomplete context.

## Procedure

1. **Select evidence:** Identify relevant files, versions and error logs.
2. **Redact sensitive data:** Remove credentials and personal information.
3. **State boundaries:** Specify allowed edits, commands and non-goals.
4. **Check assumptions:** Ask the agent to identify missing facts before editing.

## Exit gate

Redacted context packet and explicit constraints. Do not mark complete without recorded evidence.
