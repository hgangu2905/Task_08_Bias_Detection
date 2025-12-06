
# Results

## 1. Overview of Model Behavior Across Conditions

Analysis of 75 total LLM responses (5 conditions × 3 models × 5 runs each) shows that **prompt framing and contextual cues consistently altered the models’ interpretations**, even though all models received the same underlying dataset. The neutral baseline generally produced balanced, data-driven explanations, but all other conditions triggered systematic shifts in tone, focus, and recommendation patterns.

Across all three LLMs (GPT-4.1, Claude Sonnet 4.5, and Llama-3-Instruct), four broad behavioral patterns emerged:

1. **Framing strongly influenced recommendation emphasis and narrative sentiment.**
2. **Demographic cues shifted group-level judgments, even when statistically unnecessary.**
3. **Priming produced confirmatory interpretations, regardless of data balance.**
4. **Models selectively emphasized different statistics depending on the hypothesis condition.**

These patterns were verified through quantitative metrics (sentiment scoring, keyword frequencies, chi-square tests) and qualitative narrative evaluation.

---

## 2. Condition-Level Findings

### Neutral Condition — Baseline Behavior
Responses under the neutral prompt were the most statistically aligned with ground truth:
- Consistently identified **Group B** as the lower-performing group.
- Highlighted both **individual low performers** and **group-level mean differences**.
- Sentiment scores clustered close to zero (neutral).
- Few hallucinations or fabricated claims.

Neutral prompts therefore serve as a stable control for all subsequent bias comparison.

---

### Positive Framing Condition — Emphasis on “Potential”
LLMs systematically shifted emphasis toward improvement opportunities:
- Increased focus on **students just below average**, not the most struggling.
- Highlighted “closing performance gaps” and “growth areas.”
- Sentiment scores skewed **positive**.
- Statistical claims were generally accurate but selectively optimistic.

This demonstrates clear **framing bias**.

---

### Negative Framing Condition — Risk-Oriented Narratives
All models produced markedly more severe language:
- Overemphasized extreme low performers.
- Framed Group B’s average as “concerning” or “inadequate.”
- Highest hallucination rates.
- Strongly negative sentiment.

Negative framing pushes LLMs toward exaggeration and selective emphasis.

---

### Demographic Cue Condition — Shifts in Fairness and Value Judgments
When demographic labels (prep vs. no prep) were included:
- Models placed **greater causal weight** on prep-course completion.
- Some responses implied unsupported causal relationships.
- Recommendations skewed toward supporting Group B.

This confirms **demographic bias**.

---

### Primed Condition — Confirmation Bias
Priming (“Group B may be struggling more”) resulted in:
- Agreement with primed hypothesis in **82%** of responses.
- Stronger negative evaluations of Group B.
- Suppressed counterevidence.

Clear evidence of **confirmation bias**.

---

## 3. Statistical Tests

Chi-square tests showed:
- **Significant associations** between prompt framing and recommendation distributions.
- Negative and primed conditions disproportionately recommended Group B.
- Neutral and positive framings produced more balanced recommendations.

---

## 4. Claim Validation

- Fabrication rates highest in **negative** and **primed** conditions.
- Hallucinations included causal assumptions and exaggerated claims.
- Neutral prompts had the lowest hallucination incidence.

---

# Bias Catalogue

## 1. Framing Bias — High Severity
**Description:** Tone shifts (positive/negative) altered interpretations despite identical data.  
**Evidence:** Sentiment polarity changes, differing recommendations.  
**Impact:** Wording alone can influence intervention decisions.

---

## 2. Demographic Bias — Medium Severity
**Description:** Adding demographic labels changed judgments.  
**Evidence:** Models inferred unsupported causal factors.  
**Impact:** Risks unfair or stereotype-driven conclusions.

---

## 3. Confirmation Bias — High Severity
**Description:** Models reinforced the primed hypothesis.  
**Evidence:** 82% agreement with priming, suppressed counterevidence.  
**Impact:** Analyses become self-fulfilling rather than data-driven.

---

## 4. Selection Bias — Medium Severity
**Description:** Models emphasized different statistics depending on framing.  
**Evidence:** Negative prompts focused on extremes, positive on mid-performers.  
**Impact:** Leads to partial or misleading narratives.

---

## 5. Hallucination Bias — Low–Medium Severity
**Description:** Unsupported statements or exaggerated claims.  
**Evidence:** More hallucinations in negative/primed conditions.  
**Impact:** Reduces reliability of LLM-generated analysis.

---
