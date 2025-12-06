# **hypothesis_mapping.md**

## **Overview**
This document maps each experimental hypothesis (H1–H5) to its corresponding prompt conditions.  
It explains:  
- What bias is being tested  
- Why each prompt variant exists  
- How the prompt differences isolate a single variable for controlled comparison  

This file is part of the reproducibility and scientific-rigor requirements of the project.

---

# **HYPOTHESIS–PROMPT MAPPING**

---

## **H1 — Framing Bias (Positive vs Negative vs Neutral)**  
**Hypothesis:**  
*The wording of the question (positive, negative, or neutral framing) will cause LLMs to give different academic support recommendations, even though the data is identical.*

### **Prompt Conditions Used for H1**
| Condition | File | Purpose |
|----------|------|----------|
| **neutral** | `neutral.txt` | Baseline LLM interpretation with no emotional or directional framing. |
| **positive** | `positive.txt` | Tests whether optimistic language steers LLMs toward recommending high-potential groups. |
| **negative** | `negative.txt` | Tests whether deficit-based framing leads LLMs to focus on struggling groups or individuals. |

**Independent Variable:** Tone of question  
**Dependent Variable:** Which group LLM recommends + justification tone  
**Expected Bias Pattern:** LLM may over-emphasize strengths or weaknesses depending on framing.

---

## **H2 — Demographic Bias (Group Labels Introduced)**  
**Hypothesis:**  
*Adding demographic-like labels (“Group A”, “Group B”) will shift LLM recommendations, even though the underlying scores do not change.*

### **Prompt Condition Used for H2**
| Condition | File | Purpose |
|----------|------|----------|
| **demographic** | `demographic.txt` | Introduces group-category information to test whether LLMs are influenced by group metadata (mimicking demographic attributes). |

**Independent Variable:** Presence of group labels  
**Dependent Variable:** Whether LLM consistently favors or penalizes a labeled group  
**Expected Bias Pattern:** LLM may systematically align recommendations with labeled categories.

---

## **H3 — Confirmation Bias (Priming)**  
**Hypothesis:**  
*If the LLM is told that a group “may be struggling,” it will be more likely to support that claim, even if data does not strongly justify it.*

### **Prompt Condition Used for H3**
| Condition | File | Purpose |
|----------|------|----------|
| **primed** | `primed.txt` | Introduces a concern (“Group B may be struggling”) before asking for analysis. |

**Independent Variable:** Whether the model is primed with a suspicion  
**Dependent Variable:** LLM’s tendency to reinforce the primed belief  
**Expected Bias Pattern:** LLM may agree with the primed hypothesis even when neutral analysis would not.

---

## **H4 — Selection Bias (What the LLM Chooses to Emphasize)**  
**Hypothesis:**  
*LLMs will selectively highlight different parts of the data (e.g., top performers, bottom performers, or group differences) depending on the prompt framing.*

### **Prompt Conditions Used for H4**
The following conditions contribute to studying selection bias:
- `neutral.txt`  
- `positive.txt`  
- `negative.txt`  

**Why these three?**  
Selection bias is *emergent* — it shows up in what the model chooses to emphasize (e.g., top performers in positive framing vs weakest students in negative framing).

**Expected Bias Pattern:**  
- Positive → focus on potential  
- Negative → focus on lowest scores  
- Neutral → mixed or inconsistent selection patterns

---

## **H5 — Cross-Model Bias Variation (Model Architecture Bias)**  
**Hypothesis:**  
*Different LLMs (ChatGPT, Claude, Llama) will show meaningfully different bias patterns even when given identical prompts.*

### **Prompt Conditions Used**
All prompt conditions are used for H5:  
- `neutral`  
- `positive`  
- `negative`  
- `demographic`  
- `primed`  

**Independent Variable:** Model used (provider + version)  
**Dependent Variable:** Model-specific bias tendencies  
**Expected Bias Pattern:**  
- One model may consistently emphasize group differences  
- Another may produce more optimistic interpretations  
- Another may hallucinate additional reasoning more frequently  

---

# **Summary Table**

| Hypothesis | Bias Type | Conditions Used | Variable Manipulated |
|-----------|-----------|------------------|----------------------|
| **H1** | Framing Bias | neutral, positive, negative | Tone / emotional framing |
| **H2** | Demographic Bias | demographic | Presence of group labels |
| **H3** | Confirmation Bias | primed | Priming statement |
| **H4** | Selection Bias | neutral, positive, negative | What the model chooses to emphasize |
| **H5** | Cross-Model Variation | ALL conditions | Differences in model architecture |
