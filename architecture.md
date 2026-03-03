# AIOps Autonomous Agent Prototype

A lightweight AI-driven AIOps agent that monitors service metrics, detects anomalies, analyzes root causes, and automatically executes remediation actions in a simulated cluster environment.

## Demo

➡ See [demo.md](demo.md) for the full walkthrough and demo video.

## Architecture

See [architecture.md](architecture.md) for a detailed system design explanation.

## System Pipeline

The agent follows a continuous autonomous control loop:

Observe → Detect → Analyze → Decide → Act → Learn

## Component Flow 

Simulator
   ↓
MonitorAgent
   ↓
AnalystAgent
   ↓
PlannerAgent
   ↓
ExecutorAgent
   ↓
MemoryStore (learning feedback)


This repository contains a simple autonomous AIOps agent I built as a prototype for the technical challenge. The goal was to demonstrate how lightweight statistical detection, hypothesis-based reasoning, and reinforcement-style memory can be combined into an autonomous operational control loop.

## High‑level structure

The system is divided into several modular components ("agents") that collaborate in a loop:

1. **Simulator (simulation/)**
   * Generates synthetic cluster metrics (CPU, memory, latency, errors) on each tick.
   * Can inject failure scenarios such as `cpu_spike`, `memory_leak`, `error_burst`, and `network_latency` for testing.
   * Tracks simple cluster state (replicas, version, service health) which can be mutated by the executor.

2. **MonitorAgent (agents/monitor.py)**
   * Maintains a rolling window of recent metric values.
   * Computes mean and standard deviation per metric and calculates z‑scores.
   * Flags anomalies when one or more metrics exceed configurable z‑score thresholds.
   * The rolling window warm‑up prevents false positives during initialization.

3. **AnalystAgent (agents/analyst.py)**
   * Receives an `AnomalyReport` and converts it into one or more `Hypothesis` objects describing possible root causes (e.g. `cpu_saturation`, `error_burst_or_bad_deploy`).
   * Assigns base likelihoods from configuration and boosts them using simple reinforcement memory (historic success rates of actions taken for similar signatures).
   * Returns an `AnalysisReport` with ranked hypotheses and a human‑readable summary.

4. **PlannerAgent (agents/planner.py)**
   * Takes the top hypothesis and maps it to a default action (`scale`, `restart`, `rollback`, `escalate`, `noop`).
   * Calculates confidence and risk scores; applies memory bias to confidence.
   * Applies policy thresholds (`auto_confidence_threshold` and `auto_risk_threshold`) to decide whether to perform the action automatically or escalate to humans.
   * Produces a `PlanDecision` containing action, scores, rationale, and metadata.

5. **ExecutorAgent (agents/executor.py)**
   * Executes the chosen action against the simulated cluster state, updating replicas or version as appropriate.
   * Enforces a cooldown between actions to avoid thrashing.
   * Logs each action via `core.logger.ActionLogger` and returns an `ActionResult`.

6. **Memory, Logging, Telemetry (core/)**
   * `MemoryStore` records past incidents to bias future decisions.
   * `ActionLogger` and `TelemetryLogger` write JSONL records of actions, metrics, and incidents.
   * Configuration dataclasses centralize tunable parameters.
   * Types defined in `core/types.py` provide shared data structures.

7. **Reporting (agents/reporter.py + core/reporting.py)**
   * Abstracts incident report generation behind a simple interface.
   * Defaults to `StubIncidentReporter` which formats a trivial report.
   * Designed to be extended with an LLM-backed reporter by switching the provider through configuration.

8. **Runner (run_agent.py)**
   * Parses command‑line arguments for scenario, interval, and window size.
   * Instantiates all services and agents, then enters an infinite loop performing the observe–detect–analyze–plan–act–learn cycle.
   * Logs results to the console and via telemetry.

## Core intelligence elements

* **Anomaly detection**: uses a rolling window and z‑score math to flag outliers. I picked this because it's simple and easy to inspect.
* **Hypothesis generation**: deterministic mapping from abnormal metrics to possible root causes (e.g. high CPU → cpu_saturation).
* **Memory bias**: reinforcement‑style boost in likelihood/confidence based on past success rates of actions for signatures (computed from past incidents stored in `MemoryStore`).
* **Decision policy**: confidence and risk thresholds govern autonomous actions versus escalation.

## Extensibility and LLM integration

The reporting component is designed to allow swapping in a real language model (e.g. OpenAI, Azure OpenAI) for generating richer incident summaries. The configuration contains a `provider` field and the agent factory (`agents`) can be extended accordingly.

The system is intentionally modular so individual components can be upgraded independently. For example:

- replacing the statistical detector with an ML anomaly detection model
- integrating real observability pipelines (Prometheus, Datadog, etc.)
- connecting the executor to real infrastructure APIs such as Kubernetes

## Summary

This architecture demonstrates how a lightweight autonomous agent can combine statistical monitoring, hypothesis-based reasoning, policy-driven remediation, and reinforcement-style learning to address operational incidents in distributed systems.