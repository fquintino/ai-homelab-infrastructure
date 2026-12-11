# Infrastructure Diagnostics

A Python-based diagnostic tool for the AI Homelab Infrastructure project.

The project is being developed incrementally as a practical Python and infrastructure engineering project.

## Objectives

The diagnostic tool will eventually collect and analyze information from:

* Operating system
* CPU
* Memory
* Storage
* Network
* Container runtimes
* Prometheus
* Infrastructure services

The long-term goal is to evolve the tool into an AI-assisted infrastructure monitoring system.

## Current Version

**v0.1.0**

Current capabilities:

* Hostname detection
* Operating system detection
* Architecture detection
* Python version detection
* CPU information
* Memory information
* Root filesystem usage
* Network interface detection
* IPv4 and IPv6 address detection
* Network interface status
* Default gateway detection
* Default gateway interface detection
* Default gateway connectivity check
* DNS resolution check
* Network reachability check
* Remote Apple Container detection
* Container state and image detection
* Published port detection
* Container memory usage and limits
* Container CPU time
* Container process count

## Requirements

* Python 3
* pip
* psutil

## Installation

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r python/diagnostics/requirements.txt
```

## Usage

Run:

```bash
python python/diagnostics/diagnostic.py
```

## Development Roadmap

### v0.1 — implemented

Basic system diagnostics:

* Operating system
* CPU
* Memory
* Storage
* Network interfaces
* IPv4 and IPv6 addresses
* Network interface status

### v0.2 — implemented

Advanced network diagnostics:

* Default gateway detection
* Default gateway interface detection
* Default gateway connectivity check
* DNS resolution check
* Network reachability check

### v0.3 — implemented

Container diagnostics:

* Running containers
* Container state
* Container image
* Published ports
* Memory usage and limits
* CPU time
* Process count

### v0.4 — planned

Prometheus integration:

* Query Prometheus
* Retrieve infrastructure metrics
* Analyze historical metrics

### v0.5

Structured output:

* JSON
* Machine-readable reports
* Exit codes
* Logging

### v0.6

FastAPI:

* REST API
* Diagnostic endpoints
* Health endpoint
* JSON responses

### v0.7

AI integration:

* Local LLM
* Infrastructure analysis
* Natural-language explanations

### v0.8

RAG:

* Qdrant
* Infrastructure documentation
* Troubleshooting knowledge base

### v1.0

AI Infrastructure Monitoring Agent.

Potential capabilities:

* Infrastructure health analysis
* Anomaly detection
* Metric analysis
* Container analysis
* Log analysis
* Troubleshooting recommendations
* Natural-language infrastructure queries

## Architecture

```text
Python Diagnostics
       │
       ├── System
       ├── CPU
       ├── Memory
       ├── Storage
       ├── Network
       └── Container Runtime
              │
              ▼
          Prometheus
              │
              ▼
          AI Analysis
              │
              ▼
           Local LLM
```

## Portfolio Purpose

This project demonstrates practical experience with:

* Python
* Linux
* Infrastructure
* Networking
* Containerization
* Monitoring
* Prometheus
* APIs
* AI
* RAG
* Observability
* MLOps

The project is developed against a real homelab environment rather than a purely theoretical example.