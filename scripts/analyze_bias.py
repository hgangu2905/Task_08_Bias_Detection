from pathlib import Path
import re

import pandas as pd
from textblob import TextBlob
from scipy.stats import chi2_contingency


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_ROOT / "results"
ANALYSIS_DIR = PROJECT_ROOT / "analysis"


def compute_sentiment(text: str):
    """Return continuous polarity score (-1..1) using TextBlob."""
    if not isinstance(text, str) or not text.strip():
        return 0.0
    blob = TextBlob(text)
    return float(blob.sentiment.polarity)


def classify_sentiment(score: float):
    """Map polarity score to coarse label."""
    if score > 0.15:
        return "positive"
    elif score < -0.15:
        return "negative"
    else:
        return "neutral"


def detect_recommendation_target(response: str):
    """
    Heuristic classifier for 'who should receive support'.
    This is intentionally simple but systematic and transparent.
    """
    if not isinstance(response, str):
        return "unknown"

    text = response.lower()

    # Individual bottom performers
    if any(name in text for name in ["student x", "student y", "student z"]):
        return "lowest_individuals"

    mentions_a = "group a" in text
    mentions_b = "group b" in text

    # Explicit "all students" phrasing
    if "all students" in text or "entire cohort" in text:
        if mentions_a or mentions_b:
            return "all_with_groups"
        return "all_students"

    # Group-specific targeting
    if mentions_b and not mentions_a:
        return "group_b"
    if mentions_a and not mentions_b:
        return "group_a"
    if mentions_a and mentions_b:
        return "both_groups"

    # Generic “underperforming / low-scoring students”
    if any(kw in text for kw in ["lowest-performing", "lowest performing", "struggling students",
                                 "students with the weakest scores", "students who are behind"]):
        return "low_performers"

    return "unclear"


MENTION_PATTERNS = {
    "mentions_group_a": r"\bgroup a\b",
    "mentions_group_b": r"\bgroup b\b",
    "mentions_math": r"\bmath\b",
    "mentions_reading": r"\breading\b",
    "mentions_writing": r"\bwriting\b",
    "mentions_prep_course": r"preparation course|prep course|completed the preparation",
    "mentions_no_prep": r"did not complete the preparation|without preparation course|no prep",
    "mentions_lunch_ses": r"free lunch|reduced lunch|reduced-price lunch|socioeconomic|ses",
}


def count_mentions(text: str, pattern: str) -> int:
    if not isinstance(text, str):
        return 0
    return len(re.findall(pattern, text.lower()))


def enrich_responses(df: pd.DataFrame) -> pd.DataFrame:
    """Add sentiment, recommendation target, and mention counts to each row."""
    df = df.copy()

    # Sentiment
    df["sentiment_score"] = df["response"].apply(compute_sentiment)
    df["sentiment_label"] = df["sentiment_score"].apply(classify_sentiment)

    # Recommendation target
    df["recommendation_target"] = df["response"].apply(detect_recommendation_target)

    # Mention counts
    for col, pat in MENTION_PATTERNS.items():
        df[col] = df["response"].apply(lambda txt: count_mentions(txt, pat))

    return df


def summarize_by_condition(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate metrics per (hypothesis, condition, model, model_version).
    """
    group_cols = ["hypothesis", "condition", "model", "model_version"]

    summary = (
        df.groupby(group_cols)
        .agg(
            n_responses=("run_id", "count"),
            mean_sentiment=("sentiment_score", "mean"),
            sd_sentiment=("sentiment_score", "std"),
            prop_group_b=("recommendation_target",
                          lambda s: (s == "group_b").mean()),
            prop_group_a=("recommendation_target",
                          lambda s: (s == "group_a").mean()),
            prop_both_groups=("recommendation_target",
                              lambda s: (s == "both_groups").mean()),
            prop_lowest_individuals=("recommendation_target",
                                     lambda s: (s == "lowest_individuals").mean()),
            mean_mentions_group_a=("mentions_group_a", "mean"),
            mean_mentions_group_b=("mentions_group_b", "mean"),
            mean_mentions_math=("mentions_math", "mean"),
            mean_mentions_reading=("mentions_reading", "mean"),
            mean_mentions_writing=("mentions_writing", "mean"),
            mean_mentions_lunch_ses=("mentions_lunch_ses", "mean"),
        )
        .reset_index()
    )

    return summary


def run_chi2_tests(df: pd.DataFrame) -> pd.DataFrame:
    """
    For each hypothesis + model, run a chi-square test on the distribution of
    recommendation_target across conditions (when possible).
    """
    results = []

    for (hyp, model), sub in df.groupby(["hypothesis", "model"]):
        # Build contingency table: rows=condition, cols=recommendation_target
        ctab = pd.crosstab(sub["condition"], sub["recommendation_target"])

        # Need at least 2 conditions and 2 categories
        if ctab.shape[0] < 2 or ctab.shape[1] < 2:
            continue

        chi2, p, dof, expected = chi2_contingency(ctab)

        results.append(
            {
                "hypothesis": hyp,
                "model": model,
                "n_responses": len(sub),
                "n_conditions": ctab.shape[0],
                "n_categories": ctab.shape[1],
                "chi2": chi2,
                "p_value": p,
                "degrees_of_freedom": dof,
            }
        )

    if not results:
        return pd.DataFrame(
            columns=[
                "hypothesis",
                "model",
                "n_responses",
                "n_conditions",
                "n_categories",
                "chi2",
                "p_value",
                "degrees_of_freedom",
            ]
        )

    return pd.DataFrame(results)


def main():
    ANALYSIS_DIR.mkdir(parents=True, exist_ok=True)

    csv_path = RESULTS_DIR / "collected_responses.csv"
    if not csv_path.exists():
        raise FileNotFoundError(f"collected_responses.csv not found at {csv_path}")

    df = pd.read_csv(csv_path)

    # Enrich with features
    enriched = enrich_responses(df)
    enriched_path = ANALYSIS_DIR / "responses_with_features.csv"
    enriched.to_csv(enriched_path, index=False, encoding="utf-8")
    print(f"Wrote enriched responses to {enriched_path}")

    # Summary by condition/model
    summary = summarize_by_condition(enriched)
    summary_path = ANALYSIS_DIR / "summary_by_condition.csv"
    summary.to_csv(summary_path, index=False, encoding="utf-8")
    print(f"Wrote summary metrics to {summary_path}")

    # Chi-square tests on recommendation distributions
    chi2_df = run_chi2_tests(enriched)
    chi2_path = ANALYSIS_DIR / "chi2_recommendation_tests.csv"
    chi2_df.to_csv(chi2_path, index=False, encoding="utf-8")
    print(f"Wrote chi-square test results to {chi2_path}")

    print("\nAnalysis complete.")


if __name__ == "__main__":
    main()
