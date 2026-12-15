# Drone Mission Agent

An LLM agent that turns a plain-English mission ("survey the north field and report anything unusual") into a flight plan, **checks the plan against safety rules written in code**, flies it in PX4 SITL + Gazebo, detects objects with a camera model, and writes a short report backed by evidence.

The point: **an LLM can propose, but deterministic code decides what is allowed to execute** — and how well that works is measurable.

## Status

In progress. Plan: [docs/plan.md](docs/plan.md). Current milestone: M0 (simulator works).

## Architecture

```
User text
   |
   v
[1 Planner (LLM)]  -- tool calling --> proposes a Mission (JSON)
   |
   v
[2 Validator (pure code)]  -- rejects / clamps / asks for clarification
   |  (approved mission only)
   v
[3 Executor (MAVSDK)]  --> PX4 SITL + Gazebo world
   |                           |
   |                           v
   |                     camera frames
   |                           |
   |                           v
   |                   [4 Perception (detector)]
   v                           |
[5 Safety monitor (code only)]: battery, geofence, link loss -> return home
   |
   v
[6 Reporter (LLM)]: summary + evidence (frame IDs, positions)
   |
   v
[7 Trace log]: every step saved as JSON so any run can be replayed and scored
```

Design rules:

1. The LLM never talks to the flight controller. Only the executor sends commands.
2. Safety limits live in code, in one file, with unit tests. Prompts are not safety.
3. Mission schema is strict (Pydantic). Anything that does not parse is rejected.
4. Every decision is logged with a reason (accepted, clamped, rejected, needs clarification).
5. Three outcomes, not two: execute, reject, or ask a question.

## Repository layout

```
drone-mission-agent/
  README.md
  docker-compose.yml
  pyproject.toml
  src/
    api/            # FastAPI routes
    agent/          # planner.py, reporter.py, prompts/
    safety/         # validator.py, monitor.py, limits.yaml
    control/        # executor.py (MAVSDK)
    perception/     # detector.py, ground_truth.py
    models/         # mission.py (Pydantic schema)
  sim/              # Gazebo world files, launch scripts
  benchmark/
    missions.yaml
    run_benchmark.py
    results/
  tests/
  docs/
    plan.md
    architecture.md
    report.md
```

## Setup

```bash
# backend
pip install -e .
pytest

# simulator (outside Docker for now): see PX4 docs, then
# sim/run_demo.sh   # coming in M0
```

## License

TBD before public release.
