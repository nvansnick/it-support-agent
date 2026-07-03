# IT Support Agent

An AI agent that autonomously investigates server incidents, takes corrective action, and knows when to call in a human.

Given a plain-English incident report (e.g. *"payment-server-01 is timing out"*), the agent uses tool calling to check server health, pull recent logs, and reason about the root cause — then either restarts the affected service or escalates to an engineer with a written summary, depending on what it finds.

## How it works

The agent runs a standard tool-use loop against an LLM (Claude by default, with an OpenAI implementation also included):

1. The model receives the incident description and a system prompt defining its responsibilities as a "Level 1 IT Responder."
2. It calls tools to gather evidence:
   - `get_server_health` — CPU / memory / status snapshot
   - `fetch_recent_logs` — last N log lines for the server
3. Based on the evidence, it decides on an action:
   - `restart_service` — for resource exhaustion (e.g. CPU/memory > 90%)
   - `escalate_to_engineer` — for issues a restart won't fix (e.g. an unreachable dependency), with a summary of the incident
4. The loop continues, feeding tool results back to the model, until it produces a final response instead of another tool call.

Server data is simulated in [`tools.py`](src/it_support_agent/tools.py) with a handful of scripted scenarios (healthy, high CPU, memory leak, dependency failure) so the agent's decision-making can be exercised end-to-end without any real infrastructure.

## Project structure

```
src/it_support_agent/
├── main.py                    # Entry point — picks an incident and runs the agent
├── schema.py                  # Tool schema shared by both agent implementations
├── tools.py                   # Simulated tool implementations (health, logs, restart, escalate)
└── agents/
    ├── anthropic_agent.py     # Agent loop using the Claude API (default)
    └── openai_agent.py        # Agent loop using the OpenAI API
```

## Requirements

- Python 3.14+
- Poetry (for dependency management)
- An API key for [Anthropic](https://console.anthropic.com/) and/or [OpenAI](https://platform.openai.com/)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/nvansnick/it-support-agent.git
   cd it-support-agent
   ```
2. Install dependencies with Poetry:
   ```bash
   poetry install
   ```
3. Create a `.env` file in the project root with your API key(s):
   ```
   CLAUDE_APIKEY=your-anthropic-key
   OPENAI_APIKEY=your-openai-key
   ```

## Usage

Run the agent (uses Claude by default, on the incident hardcoded in `main.py`):

```bash
poetry run python -m src.it_support_agent.main
```

You'll see the agent think out loud as it calls tools and arrives at a resolution:

```
--- New Incident: The db-node-02 is reporting high CPU usage and slow response times. ---

[AI Thinking...]
-> TOOL: Checking health for db-node-02...
-> TOOL: Fetching last 5 log lines for db-node-02...

[FINAL RESPONSE]: db-node-02 is healthy (12% CPU, 60% memory) with no errors in
the logs — no action needed.
```

To try a different scenario, edit the `issues` list in [`main.py`](src/it_support_agent/main.py), or swap in the OpenAI agent by importing `run_it_agent` from `agents/openai_agent.py` instead.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
