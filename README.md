# Sprints Tasks

This repository contains my practical tasks, refactoring exercises, and deliverables completed during my Sprints program.

## Completed Tasks

### 1. Refactoring a Data Processing Script (OmniCore Systems)
Refactored a legacy user ID ingestion script into a modular, fault-tolerant Python pipeline.
- **`process_users.py`**: Encapsulates ID parity checks (`% 2 == 0`) inside a reusable `process_id()` function, handles invalid string formats gracefully using `try/except ValueError`, and controls loop execution with `break` and `continue`.
- **`console_output.txt`**: Captured terminal output verifying valid processing, error skipping, and termination on `'STOP'`.
- **`email_reply.md`**: Summary report explaining how refactoring improved code readability, reusability (DRY), and pipeline stability.