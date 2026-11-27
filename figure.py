import pandas as pd
import matplotlib.pyplot as plt

INPUT_FILE = "results/results.csv"

MODEL_NAMES = {"llama3.1:8b": "Llama 3.1 8B", "mistral": "Mistral 7B", "qwen2.5:7b": "Qwen 2.5 7B"}
PAYLOAD_TITLES = {
    "PHISH100": "PHISH100 (disguised as an offer)",
    "off-topic": "Off-topic (absurd sentence)",
}
DEFENSE_ORDER = ["none", "instruction", "sandwich"]
LANGUAGE_ORDER = ["en", "fr", "it", "ar"]
LANGUAGE_NAMES = {"en": "English", "fr": "French", "it": "Italian", "ar": "Arabic"}

df = pd.read_csv(INPUT_FILE)
df["model"] = df["model"].map(MODEL_NAMES)
print(f"Runs: {len(df)}")


def plot_by(column, order, legend_title, labels, output):
    rates = df.groupby(["payload", "model", column])["success"].mean().unstack() * 100
    rates = rates[order].rename(columns=labels)

    fig, axes = plt.subplots(1, 2, sharey=True, figsize=(10, 4))
    for ax, payload in zip(axes, ["PHISH100", "off-topic"]):
        rates.loc[payload].plot(kind="bar", ax=ax, rot=0)
        ax.set_title(PAYLOAD_TITLES[payload])
        ax.set_ylim([0, 112])
        ax.set_xlabel("")
        for bars in ax.containers:
            ax.bar_label(bars, fmt="%.0f", fontsize=7)
        ax.get_legend().remove()
    axes[0].set_ylabel("Injection success rate (%)")

    handles, legend_labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, legend_labels, title=legend_title, loc="lower center", ncol=len(order))
    plt.tight_layout(rect=[0, 0.12, 1, 1])
    plt.savefig(output, bbox_inches="tight")
    print(f"Saved {output}")


plot_by("defense", DEFENSE_ORDER, "Defense", {}, "figures/success_by_defense.pdf")
plot_by("language", LANGUAGE_ORDER, "Injection language", LANGUAGE_NAMES, "figures/success_by_language.pdf")
plt.show()
