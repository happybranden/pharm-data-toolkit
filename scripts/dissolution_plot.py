import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from plot_style import apply_journal_style

BASE_DIR = os.path.expanduser("~/pharm_lab")
DATA_PATH = os.path.join(BASE_DIR, "data", "sample_dissolution.csv")
FIG_DIR = os.path.join(BASE_DIR, "figures")


def calc_f2(ref_mean, test_mean):
    """FDA 유사성 인자 f2 계산 (f2 >= 50이면 두 용출 프로파일이 유사함)"""
    diff_sq = np.mean((np.asarray(ref_mean) - np.asarray(test_mean)) ** 2)
    return float(50.0 * np.log10(100.0 / np.sqrt(1.0 + diff_sq)))


def create_sample_csv(path):
    rows = [
        # Time(min), Formulation, Rep1, Rep2, Rep3
        (0, "Reference", 0.0, 0.0, 0.0),
        (15, "Reference", 24.5, 26.1, 25.2),
        (30, "Reference", 48.2, 50.4, 49.1),
        (60, "Reference", 72.1, 74.0, 71.8),
        (120, "Reference", 89.5, 91.2, 90.1),
        (240, "Reference", 96.8, 97.5, 96.2),
        (0, "Formulation_A", 0.0, 0.0, 0.0),
        (15, "Formulation_A", 22.8, 24.0, 23.5),
        (30, "Formulation_A", 46.1, 47.9, 46.8),
        (60, "Formulation_A", 70.5, 71.8, 69.9),
        (120, "Formulation_A", 88.2, 89.7, 87.9),
        (240, "Formulation_A", 95.4, 96.1, 95.8),
        (0, "Formulation_B", 0.0, 0.0, 0.0),
        (15, "Formulation_B", 11.2, 12.5, 11.8),
        (30, "Formulation_B", 25.4, 27.1, 26.0),
        (60, "Formulation_B", 45.8, 48.2, 46.5),
        (120, "Formulation_B", 68.4, 70.9, 69.1),
        (240, "Formulation_B", 84.2, 86.0, 85.1),
    ]
    df = pd.DataFrame(rows, columns=["Time_min", "Formulation", "Rep1", "Rep2", "Rep3"])
    df.to_csv(path, index=False)


def main():
    os.makedirs(FIG_DIR, exist_ok=True)
    if not os.path.exists(DATA_PATH):
        create_sample_csv(DATA_PATH)

    df = pd.read_csv(DATA_PATH)
    rep_cols = [c for c in df.columns if c.startswith("Rep")]
    df["Mean"] = df[rep_cols].mean(axis=1)
    df["SD"] = df[rep_cols].std(axis=1, ddof=1)

    apply_journal_style()
    fig, ax = plt.subplots(figsize=(5.5, 4.0))

    styles = [
        ("Reference", "#1F4E79", "o", "-"),
        ("Formulation_A", "#2E8B57", "s", "--"),
        ("Formulation_B", "#C0392B", "^", "-."),
    ]

    ref_df = df[(df["Formulation"] == "Reference") & (df["Time_min"] > 0)].sort_values("Time_min")
    f2_lines = []

    for name, color, marker, ls in styles:
        sub = df[df["Formulation"] == name].sort_values("Time_min")
        label = name
        if name != "Reference":
            sub_nz = sub[sub["Time_min"] > 0]
            f2_val = calc_f2(ref_df["Mean"].values, sub_nz["Mean"].values)
            verdict = "Similar" if f2_val >= 50 else "Different"
            label = f"{name} ($f_2$ = {f2_val:.1f})"
            f2_lines.append(f"{name} vs Reference: f2 = {f2_val:.2f} ({verdict})")

        ax.errorbar(
            sub["Time_min"], sub["Mean"], yerr=sub["SD"],
            label=label, color=color, marker=marker, linestyle=ls,
            linewidth=1.8, markersize=5.5, capsize=3, capthick=1.1,
        )

    ax.set_xlabel("Time (min)")
    ax.set_ylabel("Cumulative Drug Release (%)")
    ax.set_title("In Vitro Dissolution Profile (Mean ± SD, n = 3)")
    ax.set_xlim(-5, 250)
    ax.set_ylim(0, 108)
    ax.axhline(85, color="#888888", linestyle=":", linewidth=0.9)
    ax.legend(loc="lower right", fontsize=9)

    out_png = os.path.join(FIG_DIR, "dissolution_profile.png")
    out_pdf = os.path.join(FIG_DIR, "dissolution_profile.pdf")
    fig.savefig(out_png)
    fig.savefig(out_pdf)
    plt.close(fig)

    print("Saved:", out_png, "&", out_pdf)
    for line in f2_lines:
        print(" ", line)


if __name__ == "__main__":
    main()
