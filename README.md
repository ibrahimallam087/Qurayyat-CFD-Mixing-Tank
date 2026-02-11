# CFD Hydraulic Analysis Toolkit

**FLOW-3D Residence Time Distribution (RTD) & Steady-State Convergence Post-Processing**

---

## Overview

This repository contains a Python post-processing script developed to automatically analyze **FLOW-3D hydraulic simulations** of water treatment basins and contact tanks.

The script processes exported CSV monitor files and generates publication-quality figures and hydraulic performance indicators used in environmental and water engineering studies.

It was designed to eliminate manual Excel work and produce repeatable, reviewer-ready results directly from CFD output.

---

## What the Script Does

From two exported files:

* `tracer.csv` → tracer transport simulation
* `steady.csv` → steady-state hydrodynamic simulation

the script automatically:

### 1) Residence Time Distribution (RTD)

* Plots outlet concentration vs time (F-curve)
* Calculates:

  * **t10** (10% tracer arrival time)
  * **t90** (90% tracer arrival time)
  * **TDT** (Theoretical Detention Time)
* Computes hydraulic performance indicators:

  * **Baffling Factor = t10 / TDT**
  * **Morrill Index = t90 / t10**
* Generates annotated RTD figure

---

### 2) Steady-State Verification

Before trusting RTD results, the flow must be hydraulically steady.
The script automatically evaluates convergence using:

* Mass-averaged Fluid Mean Kinetic Energy (MKE)
* Mass-averaged Turbulent Kinetic Energy (TKE)
* Monitoring plane velocities (R1, R2, ...)

This confirms the tracer study is performed on a physically meaningful flow field.

---

## Generated Outputs

All plots are saved automatically inside a folder:

```
/plots
```

The following high-resolution figures are produced:

* `RTD.png` — Residence Time Distribution curve
* `Mean_Kinetic_Energy.png` — flow stabilization
* `Turbulent_Kinetic_Energy.png` — turbulence stabilization
* `Plane_Velocities.png` — hydraulic balance verification

Images are saved at **600 DPI**, suitable for reports, theses, and journal submission.

---

## Hydraulic Interpretation

The indicators are commonly used in water disinfection basin evaluation:

| Indicator       | Meaning                                    |
| --------------- | ------------------------------------------ |
| t10             | earliest tracer arrival (short-circuiting) |
| t90             | complete mixing time                       |
| TDT             | theoretical detention time                 |
| Baffling Factor | effective volume utilization               |
| Morrill Index   | degree of mixing                           |

Typical interpretation:

* High baffling factor → efficient contact tank
* Low baffling factor → dead zones or short-circuiting
* High Morrill index → strong recirculation/mixing

---

## Requirements

Python 3.8+ with:

```
pandas
numpy
matplotlib
```

Install dependencies:

```
pip install pandas numpy matplotlib
```

---

## How to Use

1. Export monitor data from FLOW-3D:

   * Global history → `steady.csv`
   * Flux surface tracer monitor → `tracer.csv`

2. Place both files in the same folder as the script.

3. Run:

```
python rtd_analysis.py
```

4. Results will appear automatically in:

```
/plots
```

---

## Example Applications

* Chlorine contact tanks
* Disinfection basins
* Sedimentation tanks
* Hydraulic retention studies
* Mixing performance evaluation
* CFD validation for environmental engineering

---

## Motivation

In many CFD water treatment studies, RTD analysis is still performed manually using spreadsheets.
This project was created to:

* reduce analysis time,
* improve reproducibility,
* provide standardized hydraulic performance metrics,
* produce reviewer-quality figures automatically.

---

## Author

**Ibrahim Thabet Allam**
Aerospace Engineer — CFD Simulation & Environmental Hydraulics
Cairo University

---

## License

This project is open-source and free to use for academic and research purposes.
