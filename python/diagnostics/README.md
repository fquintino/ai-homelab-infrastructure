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
* Apple Container configuration through environment variables
* Local mode that skips remote container diagnostics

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

Run the full diagnostic:

```bash
python python/diagnostics/diagnostic.py
```

Run local checks only:

```bash
python python/diagnostics/diagnostic.py --local
```

`--local` skips the remote Apple Container checks but still runs system, CPU, network, memory, and disk checks.

## Configuration

Apple Container settings are read from environment variables:

| Variable | Default | Purpose |
| --- | --- | --- |
| `DIAGNOSTIC_REMOTE_HOST` | `aiserver@192.168.1.20` | SSH target |
| `DIAGNOSTIC_SSH_KEY` | `~/.ssh/id_ed25519_homelab` | SSH private key |
| `DIAGNOSTIC_CLI` | `/Users/aiserver/Library/Application Support/dev.wouter.davit/platform/1.3.1/bin/container` | `container` CLI path |

Example:

```bash
export DIAGNOSTIC_REMOTE_HOST="aiserver@192.168.1.20"
export DIAGNOSTIC_SSH_KEY="$HOME/.ssh/id_ed25519_homelab"
export DIAGNOSTIC_CLI="/Users/aiserver/Library/Application Support/dev.wouter.davit/platform/1.3.1/bin/container"
python python/diagnostics/diagnostic.py
```

If the SSH key is missing, the Apple Container section reports a clear error instead of running the SSH command; the rest of the diagnostic still runs.

## Tests

```bash
python3 python/diagnostics/test_diagnostic.py -v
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