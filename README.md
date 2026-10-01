# Therma-FinOps: Thermal-Aware Cloud Offloading Engine

A prototype workload management system that monitors local CPU temperature and multi-dimensional system risk in real-time, automatically offloading remaining tasks to an AWS EC2 instance (via Docker) when the risk index exceeds a threshold.

---

## Overview

Therma-FinOps models the decision to continue local execution versus cloud offloading using a Unified Risk Index (URI) that blends:

- Hardware depreciation risk
- Cloud execution risk
- Queue urgency

This project is designed as a prototype for thermal-aware, cost-aware workload offloading.

---

## Architecture

- `main.py` — entry point and orchestrator
- `local_monitor.py` — monitors temperature and computes URI decisions
- `uri_engine.py` — pure mathematical risk model
- `uri_config.py` — all tunable constants
- `offload_decision.py` — cloud execution pipeline
- `cloud_executor.py` — SSH + Docker execution on EC2
- `tracker.py` — analytics and summary reporting

---

## Quick Start

1. Update `.env` with your EC2 details.
2. Install dependencies:
   ```bash
   pip install paramiko python-dotenv
   ```
3. Run:
   ```bash
   python main.py
   ```

---

## Trigger Modes

Set `TRIGGER_MODE` in `.env`:

- `uri` — default, uses the Unified Risk Index
- `threshold` — legacy CPU temperature-only trigger

---

## EC2 Setup

See `aws_setup_guide.md` for the AWS Academy EC2 and Docker setup flow.

---

## Testing

```bash
python -m unittest test_uri_engine -v
python -m unittest test_spot_price_feed -v
```

---

## License

This project is provided as a prototype for research and experimentation.
