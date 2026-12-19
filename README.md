<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:6366F1,100:06B6D4&height=200&section=header&text=Sprints%20Tasks&fontSize=56&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Practical%20tasks%20%E2%80%A2%20Refactoring%20%E2%80%A2%20Pipelines%20%E2%80%A2%20Git%20%E2%80%A2%20GenAI&descAlignY=60&descSize=16" alt="Sprints Tasks banner"/>

<p>
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/SQLite-Pipeline-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"/>
  <img src="https://img.shields.io/badge/Git-Workflow-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git"/>
  <img src="https://img.shields.io/badge/Gemini-API-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini"/>
  <img src="https://img.shields.io/badge/Tasks-4%20Completed-22C55E?style=for-the-badge" alt="Tasks completed"/>
</p>

<p><i>A collection of hands-on deliverables from my <b>Sprints</b> program, from clean code to cloud-ready AI prototypes. 🚀</i></p>

</div>

---

## 🧰 Tech Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,sqlite,git,github,md,vscode&perline=6" alt="Tech stack icons"/>

</div>

---

## 🗺️ Program Roadmap

```mermaid
flowchart LR
    A([🏁 Sprints Program]) --> B["🧹 Task 1<br/>Refactoring"]
    A --> C["🗄️ Task 2<br/>SQLite Pipeline"]
    A --> D["🌿 Task 3<br/>Git Workflow"]
    A --> E["🤖 Task 4<br/>GenAI Chatbot"]

    B --> B1["Clean, modular,<br/>DRY Python"]
    C --> C1["Fault-tolerant<br/>data handover"]
    D --> D1["Distributed VCS<br/>migration plan"]
    E --> E1["Strategy +<br/>Gemini prototype"]

    style A fill:#6366F1,color:#fff,stroke:#4338CA
    style B fill:#F59E0B,color:#fff,stroke:#B45309
    style C fill:#10B981,color:#fff,stroke:#047857
    style D fill:#EF4444,color:#fff,stroke:#B91C1C
    style E fill:#8B5CF6,color:#fff,stroke:#6D28D9
```

## 📚 Table of Contents

| # | Task | Client | Focus | Stack |
|:-:|------|--------|-------|-------|
| 1 | [Data Processing Refactor](#-task-1--refactoring-a-data-processing-script) | OmniCore Systems | Clean code, error handling | ![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white) |
| 2 | [SQLite Pipeline Handover](#-task-2--sqlite-data-pipeline-handover) | Bayan metadata feed | ETL, resource safety | ![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white) ![SQLite](https://img.shields.io/badge/-SQLite-003B57?logo=sqlite&logoColor=white) |
| 3 | [Distributed Git Workflow](#-task-3--a-modern-distributed-git-workflow) | NexusFlow AI | Version control strategy | ![Git](https://img.shields.io/badge/-Git-F05032?logo=git&logoColor=white) ![GitHub](https://img.shields.io/badge/-GitHub-181717?logo=github&logoColor=white) |
| 4 | [Multilingual Chatbot + Gemini](#-task-4--multilingual-chatbot-strategy--gemini-prototype) | GlobalTech Retail | GenAI, prompting, evaluation | ![Gemini](https://img.shields.io/badge/-Gemini-8E75B2?logo=googlegemini&logoColor=white) |

---

## 🧹 Task 1 · Refactoring a Data Processing Script

> **Client:** OmniCore Systems  
> **Goal:** Turn a legacy user-ID ingestion script into a modular, fault-tolerant Python pipeline.

### 🔄 How the pipeline flows

```mermaid
flowchart TD
    S([▶️ Start]) --> I[/"Read next user input"/]
    I --> Q{"input == 'STOP'?"}
    Q -- Yes --> E([🛑 Terminate loop])
    Q -- No --> V{"Valid integer?<br/>try / except ValueError"}
    V -- No --> W["⚠️ Report error<br/>continue"]
    W --> I
    V -- Yes --> P{"process_id():<br/>id % 2 == 0 ?"}
    P -- Even --> EV["✅ Handle even ID"]
    P -- Odd --> OD["✅ Handle odd ID"]
    EV --> I
    OD --> I

    style S fill:#22C55E,color:#fff
    style E fill:#EF4444,color:#fff
    style W fill:#F59E0B,color:#fff
```

### 📦 Deliverables

| File | What it does |
|------|--------------|
| 🐍 **`process_users.py`** | Encapsulates ID parity checks (`% 2 == 0`) in a reusable `process_id()` function, handles invalid strings gracefully with `try/except ValueError`, and controls the loop with `break` / `continue`. |
| 🖥️ **`console_output.txt`** | Captured terminal output proving valid processing, error skipping, and termination on `'STOP'`. |
| ✉️ **`email_reply.md`** | Summary report on how the refactor improved readability, reusability (**DRY**), and pipeline stability. |

---

## 🗄️ Task 2 · SQLite Data Pipeline Handover

> **Goal:** Parse a raw metadata feed, persist the valid rows, and export a clean CSV, without ever leaving the database locked.

### 🔄 Pipeline architecture

```mermaid
flowchart LR
    RAW[("📥 Raw metadata feed")] --> PARSE["🧩 Parse into<br/>dictionaries"]
    PARSE --> CHECK{"Row valid?"}
    CHECK -- "✅ 24 valid" --> DB[("🗃️ bayan_metadata.db")]
    CHECK -- "❌ 2 malformed" --> SKIP["Skipped and logged"]
    DB --> FILTER["🔎 Filter<br/>active records"]
    FILTER --> CSV["📄 clean_export.csv<br/>11 records"]
    DB -.-> FIN["🔒 finally:<br/>close cursor + connection"]
    CSV -.-> FIN

    style RAW fill:#64748B,color:#fff
    style DB fill:#003B57,color:#fff
    style CSV fill:#22C55E,color:#fff
    style SKIP fill:#F59E0B,color:#fff
    style FIN fill:#6366F1,color:#fff
```

### 📊 Results at a glance

| ✅ Valid records | ❌ Malformed rows | 📤 Exported (active) |
|:---------------:|:----------------:|:--------------------:|
| **24** → `bayan_metadata.db` | **2** skipped | **11** → `clean_export.csv` |

**Export format:** standard comma-separated columns `id, language, status, word_count`, with no trailing blank lines.

### 🛡️ Error handling & lock prevention

All database and export operations run inside a `try / except` block that catches and logs errors without crashing. A `finally` block then **always** closes the cursor and connection, even when an exception occurs, so the database is never left locked.

```python
try:
    # parse → insert → export
    ...
except Exception as exc:
    logger.error("Pipeline error: %s", exc)
finally:
    cursor.close()
    connection.close()   # always runs, so no locked database 🔓
```

---

## 🌿 Task 3 · A Modern Distributed Git Workflow

> **Client:** NexusFlow AI  
> **Goal:** Propose a migration from a centralized pod to Git and GitHub, with a clear branching model.

### 🌳 Staged release model

```mermaid
gitGraph
    commit id: "initial"
    branch develop
    checkout develop
    commit id: "setup"
    branch feature/login
    checkout feature/login
    commit id: "add login"
    commit id: "tests"
    checkout develop
    merge feature/login id: "merge login"
    branch feature/api
    checkout feature/api
    commit id: "add api"
    checkout develop
    merge feature/api id: "merge api"
    checkout main
    merge develop id: "release v1.0" tag: "v1.0"
```

### 📦 Deliverables

| File | What it covers |
|------|----------------|
| 📝 **`migration_proposal.md`** | SDLC, Git vs. GitHub, distributed vs. centralized VCS, the 3-stage file lifecycle, Commit IDs, and a daily cheat sheet. |
| 🖼️ **`branching_strategy_diagram.png`** (or `.pdf` / `.jpg`) | Staged release diagram showing `main`, `develop`, and feature integration. |

### ⚡ Daily cheat sheet

```bash
git pull --rebase     # 1️⃣ sync with the team without noisy merge commits
git commit            # 2️⃣ snapshot your work
git push              # 3️⃣ share it with the world 🌍
```

### 🔁 The 3-stage file lifecycle

```mermaid
flowchart LR
    WD["📝 Working<br/>Directory"] -- "git add" --> SA["📦 Staging<br/>Area"]
    SA -- "git commit" --> LR["🗂️ Local<br/>Repository"]
    LR -- "git push" --> RR["☁️ Remote<br/>(GitHub)"]
    RR -- "git pull --rebase" --> WD

    style WD fill:#F59E0B,color:#fff
    style SA fill:#3B82F6,color:#fff
    style LR fill:#10B981,color:#fff
    style RR fill:#181717,color:#fff
```

---

## 🤖 Task 4 · Multilingual Chatbot Strategy & Gemini Prototype

> **Client:** GlobalTech Retail  
> **Goal:** Draft an executive transition memo and build a negative-prompted prototype using the Gemini API.

### 🧠 Prototype flow

```mermaid
sequenceDiagram
    autonumber
    actor U as 👤 Customer
    participant B as 🐍 gemini_bot_prototype.py
    participant E as 🔐 Environment (.env)
    participant G as ✨ Gemini API

    B->>E: Load GEMINI_API_KEY
    U->>B: Support question
    B->>B: Apply negative-prompting rules
    B->>G: generate_content(prompt)
    alt ✅ Success
        G-->>B: Response
        B-->>U: Print answer
    else ❌ Error
        G-->>B: Exception
        B-->>U: Graceful error message
    end
```

### 📊 Dual-track evaluation strategy

```mermaid
flowchart TD
    M["🌍 Multilingual Chatbot"] --> T["🔤 Translation quality"]
    M --> C["💬 Chat quality"]
    T --> BLEU["📏 BLEU score"]
    C --> HITL["🧑‍⚖️ Human-in-the-Loop"]
    C --> AB["🧪 A/B testing"]

    style M fill:#8B5CF6,color:#fff
    style T fill:#3B82F6,color:#fff
    style C fill:#10B981,color:#fff
```

### 📦 Deliverables

| File | What it does |
|------|--------------|
| 📄 **`docs/strategy_memo.md`** | Compares discriminative vs. generative models, defines negative prompting, and outlines dual-track evaluation (BLEU for translation; Human-in-the-Loop and A/B testing for chat). |
| 🐍 **`src/gemini_bot_prototype.py`** | Loads `GEMINI_API_KEY` from the environment, applies negative prompting rules, wraps `generate_content` in `try/except`, and prints the response. |
| 🗂️ **`data/sample_translations-csv.csv`** | 20 English → French support rows (`source_english_text`, `reference_french_translation`, `machine_generated_translation`) for BLEU evaluation context. |
| 🔑 **`.env.example`** | Template for required environment variables. Keep real secrets in `.env`. |

### ▶️ Run it yourself

```bash
# 1. Install the SDK
pip install google-generativeai

# 2. Configure your key
cp .env.example .env        # then add your GEMINI_API_KEY

# 3. Launch the prototype
python src/gemini_bot_prototype.py
```

> [!NOTE]
> Tested with `gemini-3.5-flash-lite`. The `google.generativeai` package logs a deprecation `FutureWarning`, so consider migrating to the newer Google GenAI SDK.

> [!WARNING]
> Never commit your real `.env` file. Only `.env.example` belongs in version control. 🔒

---

## 🎯 Key Skills Demonstrated

| 🧩 Area | 💡 What I practiced |
|---------|--------------------|
| **Clean Code** | Modular functions, DRY principle, readable control flow |
| **Error Handling** | `try / except / finally`, graceful failure, resource safety |
| **Data Engineering** | Parsing, validation, SQLite persistence, CSV export |
| **DevOps & Collaboration** | Git/GitHub workflows, branching strategy, rebase-based sync |
| **Generative AI** | Negative prompting, Gemini API, BLEU / HITL / A-B evaluation |
| **Communication** | Executive memos, proposals, and handover documentation |

---

<div align="center">

### 🌟 Thanks for stopping by!

If you found something useful, a ⭐ on the repo is always appreciated.

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:06B6D4,100:6366F1&height=120&section=footer" alt="footer wave"/>

</div>