# Section 01 — Demo

## 01.01 — Project Foundation

- [x] Project setup and dependency compatibility
- [x] settings.py — centralized configuration
- [x] db.py — shared persistent storage

## 01.02 — LocalWiki Agent

- [x] local_wiki.py — agent implementation
- [x] WikiContextProvider and sub-agents
- [x] FileSystemBackend
- [x] ParallelMCPBackend
- [x] Markdown reading and writing
- [x] URL ingestion
- [x] Image ingestion
- [x] PDF ingestion
- [x] HTML file generation

## 01.03 — CodeSearch Agent

- [ ] code_search.py — agent implementation
- [ ] WorkspaceContextProvider
- [ ] Repository search and source citations

## 01.04 — AgentOS Integration

- [ ] run.py — agent registration
- [ ] Application lifespan and resource cleanup
- [ ] config.yaml — quick prompts
- [ ] Tracing and scheduling configuration
- [ ] Deploy and test through Control Plane

## 01.05 — GitWiki Agent

- [ ] git_wiki.py — agent implementation
- [ ] GitBackend and authentication
- [ ] Automatic commits and pushes
- [ ] Test Git-based Wiki

## 01.06 — NotionWiki Agent

- [ ] notion_wiki.py — agent implementation
- [ ] NotionDatabaseBackend
- [ ] Local mirror and synchronization
- [ ] Test Notion-based Wiki

## 01.07 — Evaluations

- [ ] evals/cases.py — test definitions
- [ ] AgentAsJudgeEval
- [ ] ReliabilityEval
- [ ] evals/**main**.py — evaluation runner
- [ ] Execute all seven evaluation cases
- [ ] Inspect SQLite evaluation results

## 01.08 — Final Review

- [ ] Review TEST_LOG.md and known limitations
- [ ] End-to-end application testing
- [ ] Architecture and enterprise considerations
