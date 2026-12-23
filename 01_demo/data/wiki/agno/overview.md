# Agno Quickstart Overview

Agno’s basics guide is a progressive introduction to building agents. It moves from a single agent with tools through memory, knowledge, safeguards, multi-agent coordination, and running an AgentOS-connected application.

## Main concepts

- **Agents and tools:** Agents can invoke tools to retrieve real-time information and take actions.
- **Typed interaction:** Structured outputs and typed inputs/outputs make agent responses parseable and allow inputs and results to be validated.
- **Persistence and continuity:** Storage preserves conversations across runs; memory carries user preferences across sessions; state management tracks and persists structured state.
- **Knowledge and learning:** Agents can search loaded documents, including with hybrid search, and save or retrieve reusable learnings.
- **Safety and oversight:** Guardrails support input validation, PII detection, and prompt-injection checks. Human-in-the-loop flows can require confirmation before tools execute.
- **Composition and runtime:** Agents can be organized into teams or run in sequential workflows with agents, teams, and functions. AgentOS examples cover starting the API/runtime and connecting it to the AgentOS control plane.

## Key capabilities and learning path

The guide presents these examples in an incremental sequence:

1. [Agent with Tools](https://docs.agno.com/examples/basics/agent-with-tools) — use tools to fetch real-time data.
2. [Agent with Structured Output](https://docs.agno.com/examples/basics/agent-with-structured-output) — request structured output and inspect its parsed type.
3. [Agent with Typed Input and Output](https://docs.agno.com/examples/basics/agent-with-typed-input-output) — validate inputs and inspect parsed output types.
4. [Agent with Storage](https://docs.agno.com/examples/basics/agent-with-storage) — persist conversations across runs with session management.
5. [Agent with Memory](https://docs.agno.com/examples/basics/agent-with-memory) — remember user preferences across sessions.
6. [Agent with State Management](https://docs.agno.com/examples/basics/agent-with-state-management) — track, modify, and persist structured state.
7. [Agentic Search over Knowledge](https://docs.agno.com/examples/basics/agent-search-over-knowledge) — load documents into a knowledge base and search them with hybrid search.
8. [Agent with Learning](https://docs.agno.com/examples/basics/agent-with-learning) — save and search reusable learnings across users.
9. [Agent with Guardrails](https://docs.agno.com/examples/basics/agent-with-guardrails) — apply input validation, PII detection, and prompt-injection checks.
10. [Human in the Loop](https://docs.agno.com/examples/basics/human-in-the-loop) — require user confirmation before executing tools.
11. [Multi-Agent Team](https://docs.agno.com/examples/basics/multi-agent-team) — coordinate multiple agents as a team.
12. [Sequential Workflow](https://docs.agno.com/examples/basics/sequential-workflow) — execute agents, teams, and functions in a pipeline.
13. [Agent OS](https://docs.agno.com/examples/basics/run) — start the API/runtime and connect it to the AgentOS control plane.

## Source

[Agno Quickstart — Basics overview](https://docs.agno.com/examples/basics/overview) (accessed 2026-12-09).
