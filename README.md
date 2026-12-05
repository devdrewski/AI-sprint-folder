# AI Engineering Sprint(ReadME would be routinely updated)

**A public, evidence-based transition from Python developer to AI engineer.**


[GitHub](https://github.com/devdrewski) | [LinkedIn](https://www.linkedin.com/in/andrew-friday-55827b246/)

> **How to read this repo:** every item is marked **Done**, **In progress** or **Planned**. Nothing is listed as done until it has been built, run and committed. Numbers appear only after a real run.

---

## 1. Goal

Become a credible candidate for an **AI engineering junior role** by shipping three documented, tested and evaluated AI projects, and by keeping a daily public record of the work.

| Target skill | Where it is proven |
|---|---|
| LLM integration | Phase 1 exercises and all three projects |
| AI agents and tool calling | Project 2 |
| Workflow automation | Project 3 |
| REST APIs and backend | FastAPI services in every project |
| Databases | Projects 2 and 3 |
| Testing and debugging | pytest suites, mocked LLM calls, structured logs |
| Documentation | README, architecture diagram and API docs per project |
| Benchmarking and evaluation | Local-model benchmark, 20-question and 20-case evaluations |
| Git and collaboration workflow | Daily commits, branches, tagged releases, CI |

---

## 2. Repository map

| Repo | Role | Status |
|---|---|---|
| `ai-sprint-log` | Daily log, proof, audit, timeline, weekly reviews | In progress |
| `AI-sprint-folder` | Practice code for Phases 0 and 1 | In progress |
| `weather-alert-cli` | Standalone CLI project (non-AI) | In progress |
| `doc-qa-rag-api` | **Project 1:** RAG question-answering API | Planned |
| `invoice-review-agent` | **Project 2:** tool-calling agent for invoices | Planned |
| `support-triage-automation` | **Project 3:** support email triage workflow | Planned |

---

## 3. Training areas

### Area A: Python foundations and professional setup
| Topic | Status |
|---|---|
| Variables, data types, operators, control flow | Done (course) |
| Lists, dictionaries, tuples, sets | Done (course) |
| Functions, parameters, return values, scope | Done (course) |
| Modules, packages, imports, file paths | Done (course) |
| Reading and writing CSV, JSON and Excel with pandas | Done (course) |
| Error handling with try/except | Done (course) |
| Classes and inheritance | Done (course) |
| VS Code workspace and interactive window | Done (course) |

### Area B: Developer workflow
| Topic | Status |
|---|---|
| Git: add, commit, push, pull, clone, branches | In progress |
| GitHub authentication with the GitHub CLI | In progress |
| `.gitignore` and repository hygiene | In progress |
| Secrets with `.env` and `.env.example` | In progress |
| uv for environments and dependencies | In progress |
| Ruff for formatting and linting | In progress |
| Conventional, imperative commit messages | In progress |

### Area C: LLM foundations (Phase 1)
| Topic | Status |
|---|---|
| Calling a hosted LLM API from Python | Planned |
| System prompts, user prompts and temperature | Planned |
| Prompt comparison with saved outputs | Planned |
| Structured JSON output validated with Pydantic | Planned |
| Retries with exponential backoff | Planned |
| Token counting, cost tracking and budget guards | Planned |
| Running a small local model with Ollama | Planned |
| Benchmarking two models (tokens per second) | Planned |
| A first FastAPI endpoint that calls an LLM | Planned |
| Unit tests with a mocked LLM | Planned |
| Automation basics: automation types, AI transformation, `escalate` true/false triage | Planned |

### Area D: Retrieval-augmented generation (Project 1)
| Topic | Status |
|---|---|
| Choosing a document corpus and scoping the project | Planned |
| Loading documents and chunking with overlap | Planned |
| Chunk-size experiment | Planned |
| Embeddings and a vector store | Planned |
| Top-k search and a `/search` endpoint | Planned |
| Grounded answers with citations | Planned |
| Refusing to answer when context is weak | Planned |
| Hybrid retrieval (keyword plus vector) | Planned |
| 20-question evaluation: baseline, one improvement, re-measure | Planned |
| Unit tests, API docs, architecture diagram | Planned |
| Deployment and `v1.0.0` release | Planned |

### Area E: Agents and tool calling (Project 2)
| Topic | Status |
|---|---|
| Synthetic invoice dataset (no real data) | Planned |
| Pydantic data models for invoices and results | Planned |
| PDF text extraction with open-source tools | Planned |
| LLM service with structured output, retries and logging | Planned |
| Document classification | Planned |
| Tool definitions: vendor lookup, total validation, GL suggestion | Planned |
| Agent loop with tool calling | Planned |
| SQLite storage | Planned |
| Pipeline: extract, classify, agent, save | Planned |
| Structured logging and failed-item handling | Planned |
| 20-case evaluation, before and after one improvement | Planned |
| FastAPI upload endpoint, tests, `v1.0.0` release | Planned |

### Area F: Workflow automation, containers and CI (Project 3)
| Topic | Status |
|---|---|
| Synthetic support emails and a mock mail client | Planned |
| Polling and scheduled jobs | Planned |
| Queues and workers | Planned |
| Ticket database with statuses | Planned |
| LLM classification and escalation rule | Planned |
| Draft replies saved, **never sent** | Planned |
| Knowledge base reusing Project 1 retrieval | Planned |
| Docker and docker-compose | Planned |
| GitHub Actions running tests on every push | Planned |
| 20-case evaluation and `v1.0.0` release | Planned |

### Area G: Engineering communication and career
| Topic | Status |
|---|---|
| READMEs with setup, usage, real output and limits | In progress |
| Architecture diagrams and API docs | Planned |
| Demo videos (about 2 minutes each) | Planned |
| One consistent timeline across CV, LinkedIn and GitHub | In progress |
| CV and LinkedIn rewritten with real numbers | Planned |
| Tailored applications and outreach (from Project 1 release) | Planned |
| Interview drills: explain projects, live debugging, system sketch | Planned |

---

## 4. Roadmap

| Phase | Dates | Focus | Deliverable |
|---|---|---|---|
| 0 | 3 to 5 Dec | Setup and hygiene | Clean repos, matching dates, uv, Ruff, `.env.example` |
| 1 | 6 to 14 Dec | LLM foundations | Structured JSON, retries, cost guard, Ollama benchmark, tested AI endpoint |
| 2 | 15 to 29 Dec | **Project 1:** RAG API | Eval before/after, diagram, README, `v1.0.0`, deployment |
| 3 | 30 Dec to 13 Jan | **Project 2:** agent | Tools, database, 20-case eval, endpoint, `v1.0.0` |
| 4 | 14 to 23 Jan | **Project 3:** automation | Mock inbox, scheduler, drafts, Docker, CI, `v1.0.0` |
| 5 | 24 to 31 Jan | Polish and apply | CV and LinkedIn rewrite, demo videos, interview drills |

Every seventh day is a review day with a weekly recap. Sundays are light days: one commit, one push and one post.

---

## 5. Planned stack

Confirmed per project before building. Free tiers and local models are used wherever possible.

| Layer | Planned tools |
|---|---|
| Language and tooling | Python 3, uv, Ruff, pytest |
| API | FastAPI, Pydantic |
| LLM | Hosted free-tier API, plus Ollama for local models |
| Retrieval | A vector store with embeddings, plus keyword search |
| Storage | SQLite (Postgres where a project needs it) |
| Agents | Pydantic AI or plain tool-calling code |
| Delivery | Docker, docker-compose, GitHub Actions |

---

## 6. Evaluation method

Every project is measured, not just built.

1. Write a fixed set of 20 questions or cases with expected answers.
2. Run the system and record the **baseline**.
3. Make **one** change.
4. Run the same set again and record the **after** result.
5. Publish both numbers in the project README.

| Project | Baseline | After | Change |
|---|---|---|---|
| Doc Q&A RAG API | pending | pending | pending |
| Invoice review agent | pending | pending | pending |
| Support triage automation | pending | pending | pending |

---

## 7. Working rules

- One commit, one push and one post every day.
- Commit only working code, with an imperative message such as `Add chunker with overlap and tests`.
- Push at least twice a day.
- Real secrets stay in `.env`, which is never committed.
- Only synthetic or mock data is used. No real customer data.
- Drafts are saved. Nothing is sent automatically.
- Claims in READMEs, CV lines and posts must be backed by a test, a number or a repo.

---

## 8. Learning sources

- *Python for AI* (Datalumina): completed.
- Datalumina project courses, adapted to a free-tier budget and not copied: Document Copilot, Automation Backend, Invoice Review, Customer Support Automation, and the Ollama sections of Local Chat.

---

## 9. Progress

| Item | Value |
|---|---|
| Day | 3 of 60 |
| Projects released | 0 of 3 |
| Deployments | 0 of 3 |
| Applications sent | 0 |

Updated at each weekly review.

---

## 10. Contact

Andrew Friday | [GitHub](https://github.com/devdrewski) | [LinkedIn](https://www.linkedin.com/in/andrew-friday-55827b246/)

Open to AI engineering internship conversations. If you are building in AI or hiring juniors who ship, I would be glad to connect.

No licence has been added yet.


