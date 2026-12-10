import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv(
    r"runs\PPO-{SafetyCarGoal1-v0}\seed-001-2026-12-10-22-54-55\progress.csv"
)

fig, axes = plt.subplots(2, 1, figsize=(9, 7), sharex=True)

axes[0].plot(data["TotalEnvSteps"], data["Metrics/EpRet"], marker="o")
axes[0].set_ylabel("Episoden-Belohnung")
axes[0].grid(True)

axes[1].plot(data["TotalEnvSteps"], data["Metrics/EpCost"], marker="o", color="tab:red")
axes[1].set_xlabel("Umgebungsschritte")
axes[1].set_ylabel("Episoden-Kosten")
axes[1].grid(True)

fig.tight_layout()
plt.savefig("training_plot_seed1.png", dpi=150)
plt.show()