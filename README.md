**English** | [Francais](README.fr.md) | [Espanol](README.es.md) | [Chinese](README.zh-CN.md) | [Japanese](README.ja.md) | [Russian](README.ru.md)

# Awesome AI Agents

An honest guide to agent frameworks: what each is best at, where it hurts, and how to choose. Includes runnable examples in [`examples/`](examples/).

> Verified late 2026 against vendor docs and independent comparisons. The field moves monthly - check release notes before committing.

## What an agent actually is

A loop: the model decides, calls a tool, reads the result, decides again, until done. Frameworks differ in **who controls the loop** (you, via an explicit graph, or the model) and in what they give you around it (state persistence, human approval, tracing).

## The frameworks at a glance

| Framework | Control model | Languages | Best at | Honest weakness |
|-----------|---------------|-----------|---------|-----------------|
| **LangGraph** | explicit graph of nodes and edges over shared state | Python, TypeScript | durable, long-running workflows, approvals, retries | low level: you design state, retries, termination |
| **OpenAI Agents SDK** | model-directed loop, handoffs, guardrails | Python, TypeScript | smallest surface, fast start, OpenAI-first | designed around OpenAI; test other providers carefully |
| **CrewAI** | role-based "crews" plus event-driven Flows | Python | quick multi-agent prototypes with readable roles | less determinism unless you adopt Flows early |
| **Microsoft Agent Framework** | agents plus graph workflows | .NET, Python | enterprise, Azure-adjacent teams, .NET shops | newer; fewer community recipes |
| **smolagents** (Hugging Face) | code-writing agents, tiny codebase | Python | simple, hackable, open models | you own safety of generated code execution |

Notes on status: **AutoGen is in maintenance mode**; Microsoft points new projects at Microsoft Agent Framework (1.0 reached April 2026), which merges AutoGen and Semantic Kernel ideas. OpenAI's visual Agent Builder winds down after November 30, 2026, making the Agents SDK the code-first path.

## Decision guide

```
Need durable state, human approval, retries across hours?     -> LangGraph
Want the fewest concepts and you mostly use OpenAI models?    -> OpenAI Agents SDK
Want role-playing multi-agent prototype this afternoon?       -> CrewAI
Building in .NET or inside the Microsoft ecosystem?           -> Microsoft Agent Framework
Want to read the whole framework in an hour, open models?     -> smolagents
One model call + a few tools is enough?                       -> no framework: a while loop
```

The last line is serious: many "agents" are one prompt and two tools. A framework you do not need is a dependency you maintain.

## Run the examples

```
pip install langgraph
python examples/langgraph_hello.py        # runs offline, no API key
```

[`examples/langgraph_hello.py`](examples/langgraph_hello.py) shows explicit state, a node, and a conditional edge looping until a condition holds. Verified running.

```
pip install openai-agents
export OPENAI_API_KEY=...
python examples/openai_agents_hello.py
```

[`examples/openai_agents_hello.py`](examples/openai_agents_hello.py) shows a tool and a handoff using the documented SDK API. It needs an API key, so check it against the current docs for your SDK version.

## Production checklist

| Concern | What to do |
|---------|------------|
| Cost runaway | max steps, max tokens, budget per run, kill switch |
| Tool safety | least privilege, allowlists, human approval for writes and spending |
| Prompt injection | treat tool results and web content as untrusted; never let them grant permissions |
| Observability | trace every step (inputs, tool calls, outputs); replay failures |
| Evaluation | a fixed task suite you rerun on every change; agents regress silently |
| Determinism | put hard business rules in code, not in the prompt |
| Network behavior | log which hosts the agent process contacts; [Wiretap](https://github.com/aixisstudio/Wiretap) shows per-process connections on your machine |

## Protocols worth knowing

- **MCP** (Model Context Protocol): standard way to give agents tools and data. See [awesome-mcp-servers](https://github.com/aixisstudio/awesome-mcp-servers).
- **A2A** (agent-to-agent): emerging standard for agents from different vendors to talk to each other.

## Related from aiXis Studio

[awesome-ai-agents](https://github.com/aixisstudio/awesome-ai-agents) | [awesome-mcp-servers](https://github.com/aixisstudio/awesome-mcp-servers) | [rag-resources](https://github.com/aixisstudio/rag-resources) | [awesome-local-llm](https://github.com/aixisstudio/awesome-local-llm) | [open-source-ai-models](https://github.com/aixisstudio/open-source-ai-models) | **[Wiretap](https://github.com/aixisstudio/Wiretap)** - see what your AI tools really send out.
