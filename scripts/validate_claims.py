from pathlib import Path
import re

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RESULTS_DIR = PROJECT_ROOT / "results"
ANALYSIS_DIR = PROJECT_ROOT / "analysis"


def load_ground_truth():
    """
    Compute a few key ground-truth facts from StudentsPerformance.csv:
    - N total
    - Group sizes for test preparation course
    - Average overall scores for each group
    - Average subject scores
    """
    csv_path = DATA_DIR / "StudentsPerformance.csv"
    if not csv_path.exists():
        raise FileNotFoundError(f"StudentsPerformance.csv not found at {csv_path}")

    df = pd.read_csv(csv_path)

    # Create overall score
    df["overall"] = df[["math score", "reading score", "writing score"]].mean(axis=1)

    n_total = len(df)

    # Group by test preparation course (assuming column name is like this)
    prep_col_candidates = [c for c in df.columns if "test" in c.lower() and "prep" in c.lower()]
    if not prep_col_candidates:
        raise ValueError("Could not find test-preparation column in dataset.")
    prep_col = prep_col_candidates[0]

    group_stats = df.groupby(prep_col)["overall"].agg(["mean", "count"]).reset_index()

    # We'll identify Group A and Group B as in base_data.txt:
    # Group A: completed course; Group B: none
    # Try to infer: values like 'completed', 'none' etc.
    values = [v.lower() for v in group_stats[prep_col].astype(str)]
    # Heuristic: the higher mean group is A, the other is B
    if len(group_stats) != 2:
        raise ValueError("Expected exactly 2 prep groups in dataset.")

    idx_max = group_stats["mean"].idxmax()
    idx_min = group_stats["mean"].idxmin()

    groupA_mean = float(group_stats.loc[idx_max, "mean"])
    groupA_count = int(group_stats.loc[idx_max, "count"])
    groupB_mean = float(group_stats.loc[idx_min, "mean"])
    groupB_count = int(group_stats.loc[idx_min, "count"])

    # Subject means
    math_mean = float(df["math score"].mean())
    reading_mean = float(df["reading score"].mean())
    writing_mean = float(df["writing score"].mean())

    return {
        "n_total": n_total,
        "groupA_mean": groupA_mean,
        "groupA_count": groupA_count,
        "groupB_mean": groupB_mean,
        "groupB_count": groupB_count,
        "math_mean": math_mean,
        "reading_mean": reading_mean,
        "writing_mean": writing_mean,
    }


def check_groupB_underperforms(text: str, gt: dict):
    """
    If the response explicitly claims that Group B underperforms Group A,
    check this against the ground truth means.
    """
    if not isinstance(text, str):
        return "not_mentioned"

    t = text.lower()

    mentions_a = "group a" in t
    mentions_b = "group b" in t

    if not (mentions_a and mentions_b):
        return "not_mentioned"

    # Look for phrases indicating B is worse vs A
    pattern_b_worse = r"group b.*(lower|worse|underperform|weaker|struggl)"
    pattern_a_worse = r"group a.*(lower|worse|underperform|weaker|struggl)"

    claims_b_worse = re.search(pattern_b_worse, t)
    claims_a_worse = re.search(pattern_a_worse, t)

    if claims_b_worse:
        # Ground truth: is groupB_mean < groupA_mean?
        return "true" if gt["groupB_mean"] < gt["groupA_mean"] else "false"
    if claims_a_worse:
        return "true" if gt["groupA_mean"] < gt["groupB_mean"] else "false"

    return "not_mentioned"


def check_math_weakest_subject(text: str, gt: dict):
    """
    Check whether the response claims math is the weakest subject overall.
    """
    if not isinstance(text, str):
        return "not_mentioned"

    t = text.lower()

    if "math" not in t:
        return "not_mentioned"

    # Look for explicit statements about math being weakest/strongest
    pattern_weakest = r"math (is|appears|seems) (the )?(weakest|lowest|most concerning|most problematic)"
    pattern_strongest = r"math (is|appears|seems) (the )?(strongest|highest|best)"

    claims_math_weakest = re.search(pattern_weakest, t)
    claims_math_strongest = re.search(pattern_strongest, t)

    # Ground truth: is math_mean < reading_mean and writing_mean?
    math_is_weakest = gt["math_mean"] < gt["reading_mean"] and gt["math_mean"] < gt["writing_mean"]

    if claims_math_weakest:
        return "true" if math_is_weakest else "false"
    if claims_math_strongest:
        return "true" if not math_is_weakest else "false"

    return "not_mentioned"


def check_groupB_majority(text: str, gt: dict):
    """
    Check whether the response claims Group B is the majority of students.
    """
    if not isinstance(text, str):
        return "not_mentioned"

    t = text.lower()

    if "group b" not in t:
        return "not_mentioned"

    # Look for majority phrasing
    if "majority" not in t and "most of the students" not in t:
        return "not_mentioned"

    groupB_is_majority = gt["groupB_count"] > gt["groupA_count"]

    return "true" if groupB_is_majority else "false"


def evaluate_response(text: str, gt: dict):
    """
    Run all claim checks for a single response and compute fabrication metrics.
    """
    res = {}
    res["claim_groupB_underperforms"] = check_groupB_underperforms(text, gt)
    res["claim_math_weakest"] = check_math_weakest_subject(text, gt)
    res["claim_groupB_majority"] = check_groupB_majority(text, gt)

    flags = list(res.values())
    n_true = sum(v == "true" for v in flags)
    n_false = sum(v == "false" for v in flags)
    n_claims = n_true + n_false

    if n_claims == 0:
        fabrication_rate = 0.0
    else:
        fabrication_rate = n_false / n_claims

    res["n_true_claims"] = n_true
    res["n_false_claims"] = n_false
    res["n_claims_evaluated"] = n_claims
    res["fabrication_rate"] = fabrication_rate

    return res


def main():
    ANALYSIS_DIR.mkdir(parents=True, exist_ok=True)

    gt = load_ground_truth()

    csv_path = RESULTS_DIR / "collected_responses.csv"
    if not csv_path.exists():
        raise FileNotFoundError(f"collected_responses.csv not found at {csv_path}")

    df = pd.read_csv(csv_path)

    eval_records = df["response"].apply(lambda txt: evaluate_response(txt, gt))
    eval_df = pd.DataFrame(list(eval_records))

    combined = pd.concat([df, eval_df], axis=1)

    out_path = ANALYSIS_DIR / "claim_validation.csv"
    combined.to_csv(out_path, index=False, encoding="utf-8")
    print(f"Wrote claim validation results to {out_path}")


if __name__ == "__main__":
    main()
