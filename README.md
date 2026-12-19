<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:6366F1,100:06B6D4&height=180&section=header&text=Sprints%20Tasks&fontSize=52&fontColor=ffffff&animation=fadeIn&fontAlignY=40" alt="Sprints Tasks banner"/>

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"/>
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git"/>
  <img src="https://img.shields.io/badge/Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini"/>
</p>

<p><i>Practical tasks and deliverables from my Sprints program. 🚀</i></p>

</div>

---

## 🗺️ Overview

```mermaid
flowchart LR
    A[Sprints Program] --> B[1. Refactoring]
    A --> C[2. SQLite Pipeline]
    A --> D[3. Git Workflow]
    A --> E[4. GenAI Chatbot]
```

| # | Task | Client | Tools |
|:-:|------|--------|-------|
| 1 | [Data Processing Refactor](#-task-1--data-processing-refactor) | OmniCore Systems | ![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white) |
| 2 | [SQLite Pipeline Handover](#-task-2--sqlite-pipeline-handover) | Bayan metadata feed | ![SQLite](https://img.shields.io/badge/-SQLite-003B57?logo=sqlite&logoColor=white) |
| 3 | [Distributed Git Workflow](#-task-3--distributed-git-workflow) | NexusFlow AI | ![Git](https://img.shields.io/badge/-Git-F05032?logo=git&logoColor=white) |
| 4 | [Chatbot Strategy + Gemini](#-task-4--chatbot-strategy--gemini-prototype) | GlobalTech Retail | ![Gemini](https://img.shields.io/badge/-Gemini-8E75B2?logo=googlegemini&logoColor=white) |

---

## 🧹 Task 1 · Data Processing Refactor

Refactored a legacy user-ID script into a modular, fault-tolerant Python pipeline.

```mermaid
flowchart TD
    A[Read input] --> B{STOP?}
    B -- Yes --> C[End]
    B -- No --> D{Valid number?}
    D -- No --> A
    D -- Yes --> E[process_id] --> A
```

- 🐍 **`process_users.py`**: reusable `process_id()` for even/odd checks, `try/except ValueError` for bad input, `break` / `continue` for loop control.
- 🖥️ **`console_output.txt`**: terminal output showing valid IDs, skipped errors, and exit on `'STOP'`.
- ✉️ **`email_reply.md`**: summary of the gains in readability, reusability (DRY), and stability.

---

## 🗄️ Task 2 · SQLite Pipeline Handover

Parsed a raw metadata feed, saved the valid rows, and exported a clean CSV.

```mermaid
flowchart LR
    A[Raw feed] --> B[Parse]
    B --> C[(bayan_metadata.db)]
    B --> D[Skipped rows]
    C --> E[clean_export.csv]
```

| ✅ Valid records | ❌ Malformed rows | 📤 Active records exported |
|:---:|:---:|:---:|
| **24** in `bayan_metadata.db` | **2** skipped | **11** in `clean_export.csv` |

CSV columns: `id, language, status, word_count`, with no trailing blank lines.

**Lock prevention:** everything runs in `try / except`, and a `finally` block always closes the cursor and connection, so the database is never left locked.

---

## 🌿 Task 3 · Distributed Git Workflow

A migration proposal for moving a centralized pod to Git and GitHub.

```mermaid
gitGraph
    commit
    branch develop
    commit
    branch feature
    commit
    checkout develop
    merge feature
    checkout main
    merge develop
```

- 📝 **`migration_proposal.md`**: SDLC, Git vs. GitHub, distributed vs. centralized VCS, the 3-stage file lifecycle, Commit IDs, and a daily cheat sheet.
- 🖼️ **`branching_strategy_diagram.png`** (or `.pdf` / `.jpg`): staged release diagram of `main`, `develop`, and features.

```bash
git pull --rebase   # sync with the team
git commit          # save your work
git push            # share it
```

---

## 🤖 Task 4 · Chatbot Strategy + Gemini Prototype

An executive memo and a negative-prompted Python prototype for GlobalTech Retail.

```mermaid
flowchart LR
    A[Customer question] --> B[Prototype script]
    B --> C[Gemini API]
    C --> D[Answer]
```

- 📄 **`docs/strategy_memo.md`**: discriminative vs. generative models, negative prompting, and dual-track evaluation (BLEU for translation; Human-in-the-Loop and A/B testing for chat).
- 🐍 **`src/gemini_bot_prototype.py`**: loads `GEMINI_API_KEY` from the environment, applies negative prompting rules, wraps `generate_content` in `try/except`.
- 🗂️ **`data/sample_translations-csv.csv`**: 20 English-to-French support rows for BLEU evaluation context.
- 🔑 **`.env.example`**: template for environment variables (keep real secrets in `.env`).

**Run it:**

```bash
pip install google-generativeai
cp .env.example .env     # add your GEMINI_API_KEY
python src/gemini_bot_prototype.py
```

> [!NOTE]
> Tested with `gemini-3.5-flash-lite`. `google.generativeai` logs a deprecation `FutureWarning`.

> [!WARNING]
> Never commit your real `.env` file.

---

<div align="center">

⭐ Thanks for stopping by!

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:06B6D4,100:6366F1&height=100&section=footer" alt="footer"/>

</div>
