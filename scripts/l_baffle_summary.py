"""Redraw the headline result of the L-baffle study from the numbers reported in the paper.

Source: Liaoning Chemical Industry 52(7), 2023, Section 2.4 and Conclusions.
Values are the improvement of the 80 mm L-baffle over the single-segmental baffle.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

velocity = ["1 m/s", "3 m/s", "5 m/s"]
z_gain = [12.3, 12.4, 13.7]          # % increase in Z factor (overall performance)

fig, ax = plt.subplots(figsize=(6, 3.6), dpi=150)
bars = ax.bar(velocity, z_gain, color="#2b6cb0", width=0.55)
ax.bar_label(bars, fmt="+%.1f%%", padding=3)
ax.set_ylabel("Z-factor gain vs. segmental baffle (%)")
ax.set_xlabel("Shell-side inlet velocity")
ax.set_ylim(0, 16)
ax.set_title("80 mm L-shaped baffle: overall performance gain")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("posts/2021-l-baffle-heat-exchanger/z-gain.png")
print("saved")
