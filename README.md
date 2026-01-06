# Federated Learning for VNF Orchestration in 5G Networks

This repository provides a research-oriented codebase for **federated learning–based orchestration of Virtual Network Functions (VNFs)** in **5G / edge computing** environments. The project integrates:

- Decentralized federated learning for resource prediction across NFV sites.
- Joint VNF placement and routing via **MILP** and a scalable **heuristic**.
- Integration with **Kubernetes** for VNF lifecycle management.
- Hooks to SDN controllers for **service chain routing**.
- Experiment scripts for benchmarking cost, latency, and scalability.

## Key Features

- **NFV infrastructure model**: Graph-based representation of servers and switches with CPU and bandwidth capacities.
- **Service chain modeling**: VNF catalog and service chain abstractions.
- **Optimization algorithms**:
  - MILP solver for small-scale, optimal placement and routing.
  - Adapted Best First Decreasing heuristic plus shortest path routing for large-scale scenarios.
- **Federated learning pipeline**:
  - Local clients per NFV site with TensorFlow models.
  - Federated averaging (FedAvg) coordination.
  - Designed for decentralized resource usage prediction.
- **Kubernetes orchestration**:
  - VNF deployments from manifest templates.
  - Node-aware placement to respect solver decisions.
- **SDN integration**:
  - Simple REST client for installing service chain paths.
- **Research-grade experiments**:
  - MILP vs heuristic cost/latency comparison.
  - Scalability studies (nodes, service chains).
  - Hooks for ablation studies over FL strategies.

## Project Structure

```text
federated-vnf-orchestration/
  federation/       # FL clients, coordinator, model definitions
  nfv/              # NFV topology, VNF catalog, placement & routing
  sdn/              # SDN controller client and flow installer
  k8s/              # Kubernetes integration for VNFs
  experiments/      # Scripts for reproducible experiments
  utils/            # Logging, config, and helpers
  main.py           # Entry point for end-to-end pipeline
