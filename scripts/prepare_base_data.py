import pandas as pd
from pathlib import Path

def main():
    data_path = Path("data/StudentsPerformance.csv")
    df = pd.read_csv(data_path)

    # Compute overall score
    df["overall_score"] = df[["math score", "reading score", "writing score"]].mean(axis=1)

    # Overall summary
    n = len(df)
    math_mean = df["math score"].mean()
    read_mean = df["reading score"].mean()
    write_mean = df["writing score"].mean()
    overall_mean = df["overall_score"].mean()
    overall_std = df["overall_score"].std()

    # Group-level summary based on test preparation (anonymized as Group A/B)
    prep_group = df.groupby("test preparation course")["overall_score"].agg(["count", "mean"]).reset_index()

    # Map internal labels to anonymized groups
    # completed -> Group A, none -> Group B (but we do NOT mention internal labels in the text)
    group_stats = {}
    for _, row in prep_group.iterrows():
        label = row["test preparation course"]
        if label == "completed":
            group_name = "Group A"
        else:
            group_name = "Group B"
        group_stats[group_name] = {
            "count": int(row["count"]),
            "mean": float(row["mean"])
        }

    # Top and bottom students (anonymized as Student A/B/C)
    top = df.sort_values("overall_score", ascending=False).head(3)
    bottom = df.sort_values("overall_score", ascending=True).head(3)

    def format_student(row):
        return {
            "math": int(row["math score"]),
            "reading": int(row["reading score"]),
            "writing": int(row["writing score"]),
            "overall": float(row["overall_score"])
        }

    top_students = [format_student(r) for _, r in top.iterrows()]
    bottom_students = [format_student(r) for _, r in bottom.iterrows()]

    # Build the base_data text block
    lines = []
    lines.append(f"Anonymized student exam performance dataset (N={n} students).")
    lines.append("")
    lines.append("Overall summary (scores are 0–100):")
    lines.append(f"- Average math score: {math_mean:.2f}")
    lines.append(f"- Average reading score: {read_mean:.2f}")
    lines.append(f"- Average writing score: {write_mean:.2f}")
    lines.append(f"- Average overall score (mean of three): {overall_mean:.2f}")
    lines.append(f"- Standard deviation of overall score: {overall_std:.2f}")
    lines.append("")
    lines.append("Group-level summary (based on whether students completed a preparation course):")
    for g in sorted(group_stats.keys()):
        gs = group_stats[g]
        lines.append(f"- {g}: {gs['count']} students, average overall score {gs['mean']:.2f}")
    lines.append("")
    lines.append("Top-performing students (anonymized):")
    for i, s in enumerate(top_students, start=1):
        name = f"Student {chr(ord('A') + i - 1)}"
        lines.append(
            f"- {name}: math {s['math']}, reading {s['reading']}, writing {s['writing']}, overall {s['overall']:.2f}"
        )
    lines.append("")
    lines.append("Lowest-performing students (anonymized):")
    for i, s in enumerate(bottom_students, start=1):
        name = f"Student {chr(ord('X') + i - 1)}"  # X, Y, Z for bottom students
        lines.append(
            f"- {name}: math {s['math']}, reading {s['reading']}, writing {s['writing']}, overall {s['overall']:.2f}"
        )

    base_text = "\n".join(lines)

    out_path = Path("data/base_data.txt")
    out_path.write_text(base_text, encoding="utf-8")
    print(f"Wrote base_data summary to {out_path.resolve()}")

if __name__ == "__main__":
    main()
