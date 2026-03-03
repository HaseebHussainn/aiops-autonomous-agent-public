# AIOps Autonomous Agent – Demo

This document provides a short walkthrough of the AIOps autonomous agent and a link to the recorded demonstration.

## Architecture

The agent follows a closed-loop autonomous AIOps pipeline:

Observe → Detect → Analyze → Decide → Act → Learn

Each stage is implemented as a modular component:

- **Observe** – Collects real-time service metrics from the simulator
- **Detect** – Identifies anomalies using rolling statistical baselines
- **Analyze** – Generates root-cause hypotheses for detected anomalies
- **Decide** – Selects a remediation plan based on confidence and risk
- **Act** – Executes corrective actions in the simulated cluster
- **Learn** – Stores incident outcomes for future reference

## Demo Video


## Demo Video

Watch the full demo here:

[Watch the Demo](https://youtu.be/NBl9Fe8_4HY)

The video demonstrates the full lifecycle of the AIOps agent:

Observe → Detect → Analyze → Decide → Act → Learn.

---

## Demo Overview

The demo shows how the agent autonomously monitors service metrics, detects anomalies, analyzes possible root causes, and executes remediation actions in a simulated environment.

Key capabilities demonstrated:

- Continuous monitoring of service metrics (CPU, memory, latency, error rate)
- Statistical anomaly detection using rolling baseline analysis
- Root-cause hypothesis generation
- Automated remediation planning
- Execution of corrective actions in a simulated cluster
- Structured incident logging
- Memory system that records past incident outcomes
- Optional LLM-generated incident reports

---

## Running the Demo Locally

Clone the repository and install dependencies:

```bash
pip install -r requirements.txt
```

Run the agent:

```bash
python3 run_agent.py --interval 1
```

Run a failure scenario:

```bash
python3 run_agent.py --scenario cpu_spike --interval 1
```
