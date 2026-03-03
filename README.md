# AIOps Autonomous Agent Prototype
 
This repository contains a lightweight AI‑driven AIOps agent built as a proof‑of‑concept for an AI‑focused technical challenge. The agent is capable of detecting anomalies in simulated service metrics, analyzing potential root causes, deciding on corrective actions, executing them, and learning from outcomes. It also includes a placeholder interface for adding natural‑language incident reporting powered by an LLM.

---

## Features

- **Statistical anomaly detection** using rolling‑window z‑scores
- **Hypothesis‑based analysis** with simple memory‑influenced ranking
- **Policy‑driven planning** with confidence/risk scoring and automatic vs. escalate decisions
- **Action execution** including scaling, restarting, rollback, and escalation
- **Reinforcement memory store** biasing future decisions based on past success
- **Simulation harness** for generating failure scenarios without needing real infrastructure
- **Modular design** with separate agents and core utilities
- **Stubbed LLM reporting** ready to be replaced when API keys are available

## Getting Started

### Prerequisites

- Python 3.10+ (project tested with 3.11)
- (Optional) OpenAI/Azure API key if you intend to implement/enable the LLM reporter

### Installation

```bash
# create and activate a virtual environment (example using venv)
python -m venv .venv
source .venv/bin/activate

# install dependencies (if any are added later; currently there are none outside stdlib)
pip install -r requirements.txt
```

> The `requirements.txt` file currently only lists standard libraries; if you add packages (e.g `openai`) update it accordingly.

### Running the agent  

```bash
# simple run with default settings
python3 run_agent.py

# include a failure scenario to see the agent respond
python3 run_agent.py --scenario cpu_spike --interval 0.5

# override the monitor window size for quicker detection
python3 run_agent.py --window 10
```

Logs are written to the `logs/` directory:

- `metrics.jsonl` – raw metric points with timestamps
- `incidents.jsonl` – incident lifecycle events (detect, analyze, decide, act)
- `actions.jsonl` – executor action records

Memory persists to `memory/aiops_memory.jsonl` and is used for biasing future decisions.

### LLM Reporting (Optional)

The code includes a pluggable reporter interface. By default it uses `StubIncidentReporter` which simply formats a short summary. To enable an LLM-based reporter:

1. Set `core.config.ReportingConfig.provider` to `"openai"` or `"azure_openai"` (or a custom string).
2. Add an implementation, e.g.:
   ```python
   class OpenAIIncidentReporter:
       def __init__(self, api_key: str):
           import openai
           openai.api_key = api_key
       def generate(...):
           # call OpenAI's chat/completions endpoint using analysis/decision/result
           # return core.types.IncidentReport
   ```
3. Update `agents/reporter.build_reporter` to return the appropriate class based on config.
4. Ensure your environment has `OPENAI_API_KEY` (or Azure equivalents) and install the `openai` package.

This mechanism keeps the main agent loop untouched while allowing natural‑language incident generation.

## Architecture and Design

See [architecture.md](architecture.md) for a detailed explanation of the architecture, component responsibilities, and AI techniques used.

### Core AI concepts

- **Rolling window z‑score anomaly detection** gives simple, explainable alerts.
- **Hypothesis ranking** provides interpretable reasoning for anomalies.
- **Memory bias** introduces a very lightweight reinforcement learning flavor: actions that have historically succeeded are favored.
- **Decision thresholds** balance automation with risk, simulating a human‑in‑the‑loop safety policy.

## Assumptions & Limitations

- Metrics are *simulated*; no real infrastructure integration is present.
- Anomaly detection is purely statistical; no ML model is trained offline.
- Action outcomes are deterministic and simulated; real-world side‑effects are not modeled.
- The reporting component is a stub; real LLM usage requires API keys and additional implementation.
- No UI or network service; agent runs in a console loop.

## Future Improvements

- Replace MonitorAgent with a real ML model (e.g. autoencoder, time‑series forecasting) trained on historical data.
- Add a richer simulation, or connect to a real cluster (Kubernetes, VMs, etc.).
- Enhance PlannerAgent with trainable policy (e.g. reinforcement learning from memory store rewards).
- Implement an LLM reporter and possibly use LLMs for the analysis/planning steps.
- Add a web UI/dashboard to visualize metrics, incidents and actions in real time.
- Support configuration via YAML/JSON file or environment variables.

## Repository Contents

```
architecture.md    # architecture description (this is the file you are reading)
README.md          # this file
requirements.txt   # Python dependencies (currently minimal)
run_agent.py       # entrypoint for the agent loop

agents/            # modular agent implementations
core/              # shared utilities, types, config, logging, telemetry
simulation/        # synthetic data and failure injection
memory/            # persistent memory store (jsonl)
logs/              # runtime metrics, actions, incidents are stored here
tools/             # auxiliary scripts, e.g. replay
```

Feel free to explore the codebase; the components are intentionally small and readable.


## Demo Video

Watch the full demo here:

[Watch the Demo](https://youtu.be/NBl9Fe8_4HY)

## AI Techniques (details)

This project intentionally uses simple, explainable techniques allowing easy following of the AI reasoning:

- Detector — rolling window z-score: compute mean µ and std σ over the last N points; z = (x - µ) / σ. Points with |z| > threshold are considered anomalous. A warmup period (filling the window) prevents spurious alerts during startup.
- Hypothesis ranking — evidence scoring: the analyst constructs candidate causes (e.g. CPU saturation, memory leak) and scores them using signal correlations and memory priors. The top hypothesis includes `likelihood` and `evidence` fields.
- Planner heuristics — confidence vs risk: planner assigns a numeric `confidence` and `risk` to each recommended action. A simple gating policy executes only low-risk, high-confidence actions automatically.
- Memory update — lightweight reinforcement signal: successful actions are appended to the memory store with a `signature` and `success` flag; the planner consults memory to bias future decisions for similar signatures.



## How to run (explicit)

Run baseline (no failures):

```bash
python3 run_agent.py --interval 1
```

Run the CPU spike scenario (short interval for demo):

```bash
python3 run_agent.py --scenario cpu_spike --interval 0.5
```


---


 