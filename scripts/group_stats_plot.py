import os
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
from plot_style import apply_journal_style

BASE_DIR = os.path.expanduser("~/pharm_lab")
FIG_DIR = os.path.join(BASE_DIR, "figures")


def p_to_stars(p):
    if p < 0.001:
        return "***"
    if p < 0.01:
        return "**"
    if p < 0.05:
        return "*"
    return "ns"


def main():
    os.makedirs(FIG_DIR, exist_ok=True)

    # 샘플 데이터: 실제 사용 시 CSV에서 읽어오도록 교체
    data = {
        "Control": [100.2, 98.5, 101.4, 99.1, 100.8],
        "Candidate_1": [78.4, 81.2, 76.9, 79.5, 80.1],
        "Candidate_2": [52.1, 55.3, 49.8, 53.7, 51.4],
        "Candidate_3": [31.5, 34.2, 29.8, 32.9, 30.7],
    }
    groups = list(data.keys())
    values = [np.array(data[g], dtype=float) for g in groups]

    f_stat, anova_p = stats.f_oneway(*values)
    tukey = stats.tukey_hsd(*values)
    print(f"One-way ANOVA: F = {f_stat:.3f}, p = {anova_p:.3e}")

    apply_journal_style()
    fig, ax = plt.subplots(figsize=(5.2, 4.0))

    means = [v.mean() for v in values]
    sds = [v.std(ddof=1) for v in values]
    colors = ["#7F8C8D", "#5DADE2", "#2E86C1", "#1B4F72"]
    x = np.arange(len(groups))

    ax.bar(x, means, yerr=sds, width=0.58, color=colors, edgecolor="black",
           linewidth=0.9, capsize=4, error_kw={"elinewidth": 1.1})

    # 개별 측정값 산점도 오버레이 (최근 저널 필수 권장 스타일)
    rng = np.random.default_rng(42)
    for i, vals in enumerate(values):
        jitter = rng.uniform(-0.1, 0.1, size=len(vals))
        ax.scatter(np.full_like(vals, i) + jitter, vals, color="white",
                   edgecolor="black", s=26, zorder=3, linewidth=0.9)

    # Control 대비 유의성 별표 표기
    for i in range(1, len(groups)):
        p_val = float(tukey.pvalue[0, i])
        stars = p_to_stars(p_val)
        y_top = means[i] + sds[i] + 3.5
        ax.text(i, y_top, stars, ha="center", va="bottom", fontsize=10, fontweight="bold")
        print(f"  Control vs {groups[i]}: Tukey p = {p_val:.3e} ({stars})")

    ax.set_xticks(x)
    ax.set_xticklabels(groups)
    ax.set_ylabel("Cell Viability (%)")
    ax.set_title("Group Comparison (Mean ± SD, n = 5)")
    ax.set_ylim(0, 118)

    out_png = os.path.join(FIG_DIR, "group_comparison.png")
    out_pdf = os.path.join(FIG_DIR, "group_comparison.pdf")
    fig.savefig(out_png)
    fig.savefig(out_pdf)
    plt.close(fig)
    print("Saved:", out_png, "&", out_pdf)


if __name__ == "__main__":
    main()
