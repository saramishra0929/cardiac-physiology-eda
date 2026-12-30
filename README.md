# Cardiovascular Hemodynamics — 2-Element Windkessel Model

A self-directed computational physiology mini-project exploring how arterial resistance and compliance shape blood-pressure waveforms using Python.

## Objective
To build an intuitive, toy 0D cardiovascular model in Python and visualize how changes in arterial stiffness (compliance) alter pulse pressure and diastolic decay.

## Tools Used
- **Language:** Python (`numpy`, `matplotlib`)
- **Model:** 2-element Windkessel differential equation solved with Euler integration

## Visualizations
![Baseline aortic inflow and arterial pressure waveform](figures/windkessel_baseline.png)
![Comparison of normal vs. reduced arterial compliance](figures/compliance_comparison.png)

## Key Takeaways
- Lowering arterial compliance ($C$) increases pulse pressure (higher systolic peak and lower diastolic trough) even with identical inflow.
- **Limitations:** This is a simplified educational toy model using synthetic inflow and Euler integration rather than patient-specific cardiac MRI or clinical waveform data.

## How to Run Locally
1. Install dependencies: `pip install -r requirements.txt`
2. Run the script: `python notebooks/windkessel_model.py`
