import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("figures", exist_ok=True)

# Simulation settings (5 heartbeats at 75 bpm)
T_beat = 0.8
dt = 0.001
t = np.arange(0, 5 * T_beat, dt)

# Simple synthetic aortic inflow curve Q(t) in mL/s
def aortic_inflow(time_array, q_peak=400.0, t_sys=0.3):
    t_mod = np.mod(time_array, T_beat)
    return np.where(t_mod <= t_sys, q_peak * np.sin(np.pi * t_mod / t_sys), 0.0)

def simulate_windkessel(Q, R, C, P0=80.0):
    P = np.zeros_like(Q)
    P[0] = P0
    for i in range(1, len(Q)):
        dPdt = (Q[i - 1] - P[i - 1] / R) / C
        P[i] = P[i - 1] + dPdt * dt
    return P

Q = aortic_inflow(t)

# Baseline vs. reduced compliance (stiffer arteries)
P_normal = simulate_windkessel(Q, R=1.0, C=1.2)
P_stiff = simulate_windkessel(Q, R=1.0, C=0.6)

# Plot 1: Inflow & baseline arterial pressure
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6), sharex=True)
ax1.plot(t, Q, color="#2a6f97", linewidth=2)
ax1.set_ylabel("Aortic Flow (mL/s)")
ax1.set_title("2-Element Windkessel Model: Synthetic Cardiac Cycle")
ax1.grid(True, alpha=0.3)

ax2.plot(t, P_normal, color="#d62828", linewidth=2)
ax2.set_ylabel("Pressure (mmHg)")
ax2.set_xlabel("Time (s)")
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("figures/windkessel_baseline.png", dpi=200)
plt.close()

# Plot 2: Effect of arterial compliance
plt.figure(figsize=(8, 4.5))
plt.plot(t, P_normal, label="Normal Compliance (C = 1.2)", color="#2a6f97", linewidth=2)
plt.plot(t, P_stiff, label="Reduced Compliance / Stiffer (C = 0.6)", color="#d62828", linestyle="--", linewidth=2)
plt.title("Effect of Arterial Compliance on Pressure Waveform")
plt.xlabel("Time (s)")
plt.ylabel("Arterial Pressure (mmHg)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("figures/compliance_comparison.png", dpi=200)
plt.close()

print("Done! Saved 2 plots to figures/.")