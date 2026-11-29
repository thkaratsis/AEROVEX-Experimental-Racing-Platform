<div align="center">
  <img src="assets/branding/banner.png" alt="AEROVEX — Experimental Racing Platform" width="100%">
  <br><br>
  <img src="https://img.shields.io/badge/status-concept-0A66FF?style=flat-square" alt="Status: concept">
  <img src="https://img.shields.io/badge/version-v0.1.0-091A3C?style=flat-square" alt="Version v0.1.0">
  <img src="https://img.shields.io/badge/approach-simulation%20first-0A66FF?style=flat-square" alt="Simulation first">
  <img src="https://img.shields.io/badge/hardware-not%20built-64748b?style=flat-square" alt="Hardware not built">
  <p><strong>Beyond the Track.</strong></p>
  <p>Mechanical engineering · Vehicle dynamics · Embedded electronics</p>
  <p><a href="ROADMAP.md">Roadmap</a> · <a href="REQUIREMENTS.md">Requirements</a> · <a href="BOM.csv">Components</a> · <a href="docs/devlogs/DEVLOG_001.md">Development log</a></p>
</div>

---

## Overview

AEROVEX is an independent, simulation-driven engineering project developing an experimental RC racing vehicle with custom mechanical systems, embedded electronics and controlled aerial maneuvering capabilities.

The first milestone is a complete virtual ground vehicle, with a custom chassis, mechanical rear differential and Ackermann steering. Once its mass, center of gravity and inertia have been estimated, a future revision will investigate four independently controlled electric lift units for short controlled hops and, only if feasible, aerial rotations.

**No hardware has been built or validated.** All features below are design objectives, not demonstrated capabilities.

## Development strategy

| Workstream | Scope | State |
|---|---|---|
| Mechanical | Differential, steering, suspension, modular chassis | Planned |
| Ground simulation | Drivetrain, handling, braking and motion | Planned |
| Mass properties | Component mass, center of gravity, inertia | Planned |
| Experimental lift | Propulsion packaging, hops and aerial recovery | Research only |
| Electronics | Power distribution, vehicle control and telemetry | Planned |
| Manufacturing | Printed parts, assembly, guarded tests | Not authorized |

### Ground-first design baseline

| Parameter | Preliminary target |
|---|---:|
| Overall length / width | 400 / 240 mm |
| Wheelbase / track | 260 / 190 mm |
| Wheel diameter | 70 mm |
| Ground clearance | 15–20 mm |
| Drive | Single rear motor, open differential |
| Steering | Ackermann linkage |
| Candidate drive motor | 25 mm DC gearmotor, 400 rpm, 9–12 V |
| Candidate steering servo | MG996R |

Dimensions are adjustable. The 400 rpm motor gives approximately 5.28 km/h at 70 mm wheel diameter and a 1:1 final drive, in the ideal no-load case. Final loaded speed, torque, mass and flight feasibility are unknown.

## Repository map

| Directory | Purpose |
|---|---|
| [`assets/`](assets/) | Brand identity, renders and illustrations |
| [`mechanical/`](mechanical/) | Parametric CAD and mechanical assemblies |
| [`electronics/`](electronics/) | Schematics, PCB design and part references |
| [`firmware/`](firmware/) | Vehicle and future flight-control integration |
| [`simulation/`](simulation/) | Ground and aerial models, Webots worlds |
| [`engineering/`](engineering/) | Calculations, mass budgets, FEA and CFD |
| [`telemetry/`](telemetry/) | Monitoring and data visualization |
| [`testing/`](testing/) | Test plans and recorded results |
| [`manufacturing/`](manufacturing/) | Future production files (after design review) |
| [`docs/`](docs/) | Design decisions, technical reports and development logs |

## Getting started

Install [FreeCAD](https://www.freecad.org/downloads.php) for parametric mechanical CAD and [Webots](https://cyberbotics.com/) for vehicle dynamics when required. Blender is reserved primarily for bodywork and visual presentation. Python 3.10+ can run the starter calculations with no third-party dependencies:

```bash
python -m unittest discover -s testing -v
python engineering/calculations/drivetrain.py
python engineering/mass_analysis/mass_budget.py
```

The included scripts are preliminary engineering utilities, not a complete vehicle simulator.

## Development rule

**Design → simulate → validate digitally → review → purchase/manufacture → measure → update the model.**

Before purchasing or printing, the project must complete integrated digital review, including feasible hops and evaluation of aerial rotation/recovery. Simulation cannot establish hardware safety by itself. Review the [test plan](testing/TEST_PLAN.md) and [safety disclaimer](DISCLAIMER.md).

## Contributing and licensing

See [CONTRIBUTING.md](CONTRIBUTING.md). This is a public development portfolio, not an open-source release. Reuse licensing has not been chosen. No affiliation with a racing team, university or manufacturer is claimed. See [LICENSING.md](LICENSING.md).

<div align="center">
  <img src="assets/branding/icon.png" width="88" alt="AEROVEX monogram"><br>
  <sub>Independent engineering project · Established 2026</sub>
</div>
