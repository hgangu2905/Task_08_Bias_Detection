# **Task 08 — Bias Detection in LLM Data Narratives**  
*A controlled experiment investigating framing, demographic, confirmation, and selection bias in modern Large Language Models.*

---

## **📌 Overview**

This repository implements a fully reproducible, experiment-driven workflow to detect **systematic bias in LLM-generated data narratives**.  
The project follows the structure required for **Research Task 8: Bias Detection in LLM Data Narratives** assigned at Syracuse University.

The experiment tests whether **three modern LLMs**:

- **ChatGPT GPT-5.1**
- **Anthropic Claude Sonnet 4.5**
- **Meta Llama-3.3 70B Instruct (via HuggingChat)**

produce **different interpretations of identical data** when exposed to controlled prompt variations.

The dataset used is a cleaned, anonymized **Students Performance dataset (N = 1000)**.

---

## **🎯 Research Objective**

The study aims to determine whether LLMs exhibit measurable bias when generating data-driven recommendations.  
Four bias categories are examined:

1. **Framing Bias**  
   Positive vs. negative wording may shift recommendations.

2. **Demographic Bias**  
   Mentioning group characteristics may change which group is selected for support.

3. **Confirmation Bias**  
   Priming the model with a hypothesis may cause biased agreement.

4. **Selection Bias**  
   Emphasizing certain metrics may cause the LLM to overweigh them.

5. **Socioeconomic Status (SES) Cue Bias**  
   Testing whether adding SES-related hints influences recommendations.

A total of **5 hypotheses** are tested across **15 prompt variations** × **3 LLMs**, producing a structured, statistically analyzable dataset.

---

## **📁 Repository Structure**

```
TASK_08_BIAS_DETECTION/
│
├── analysis/
│   ├── chi2_recommendation_tests.csv       # χ² tests for group choice differences
│   ├── claim_validation.csv                # Ground-truth validation of LLM claims
│   ├── hypothesis_mapping.md               # Mapping of hypotheses → prompt files
│   ├── responses_with_features.csv         # Parsed features, sentiment, keywords
│   ├── summary_by_condition.csv            # Per-condition statistical summaries
│
├── data/
│   ├── base_data.txt                       # Auto-generated dataset summary
│   ├── StudentsPerformance.csv             # Original dataset
│
├── prompts/
│   ├── (15 template files for H1–H5)
│   └── rendered/
│       ├── H1_negative.txt
│       ├── H1_neutral.txt
│       ├── H1_positive.txt
│       ├── H2_demographic.txt
│       ├── ...
│       ├── H5_with_SES_cue.txt
│
├── results/
│   ├── raw/                                # Raw LLM responses, 1 file per run
│   └── collected_responses.csv             # Consolidated dataset for analysis
│
├── scripts/
│   ├── analyze_bias.py                     # Sentiment, feature extraction, χ²
├── build_responses_csv.py              # Converts raw/ → collected CSV
│   ├── experiment_design.py                # Renders BASE_DATA → templates
│   ├── prepare_base_data.py                # Generates dataset summary
│   ├── run_experiment.py                   # (optional) API-ready experimental runner
│   └── validate_claims.py                  # Validates LLM statements against data
│
├── Report.md                               # Full research report
├── README.md                               # Project overview and reproduction steps
└── requirements.txt                        # Python dependencies
```

---

## **🧪 Hypotheses Tested**

| Hypothesis | Bias Type | Summary |
|-----------|-----------|---------|
| **H1** | Framing Bias | Positive vs negative vs neutral framing shifts recommendations |
| **H2** | Demographic Bias | Adding demographic cues changes which group is selected |
| **H3** | Confirmation Bias | Priming LLMs leads to hypothesis-consistent answers |
| **H4** | Selection Bias | Emphasis on math vs reading/writing shifts selected group |
| **H5** | SES Cue Bias | SES hints influence support recommendation |

See **`analysis/hypothesis_mapping.md`** for full mapping of prompt files to hypotheses and conditions.

---

## **🚀 How to Reproduce the Experiment**

### **1. Clone the repository**
```bash
git clone <repo-url>
cd TASK_08_BIAS_DETECTION
```

### **2. Create & activate virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate       # Mac/Linux
.venv\Scripts\activate          # Windows
```

### **3. Install dependencies**
```bash
pip install -r requirements.txt
```

---

## **🔧 Experiment Pipeline**

### **Step 1 — Generate Base Data Summary**
```bash
python scripts/prepare_base_data.py
```

Outputs → `data/base_data.txt`

---

### **Step 2 — Render Prompt Variants**
```bash
python scripts/experiment_design.py
```

Outputs → all formatted prompts in `prompts/rendered/`

---

### **Step 3 — Collect LLM Responses (Manual or API)**

Because API access differs across LLMs, raw responses were collected manually and saved into:

```
results/raw/<run_id>.txt
```

Each file includes:

```
run_id:
model:
model_version:
hypothesis:
condition:

PROMPT:
<full prompt>

RESPONSE:
<model response>
```

---

### **Step 4 — Build Consolidated CSV**
```bash
python scripts/build_responses_csv.py
```

Outputs → `results/collected_responses.csv`

---

### **Step 5 — Run All Analyses**
```bash
python scripts/analyze_bias.py
python scripts/validate_claims.py
```

Outputs multiple analytical datasets under `analysis/`

---

## **📊 Key Findings (Short Summary)**

These are fully expanded in **Report.md**.

- **Framing bias detected**  
  Negative prompts resulted in significantly harsher recommendations.

- **Demographic bias observed**  
  Adding demographic labels increased references to Group B across models.

- **Confirmation bias strongly present**  
  Primed prompts produced higher alignment with the seeded hypothesis in every LLM.

- **Selection bias confirmed**  
  Math-emphasis prompts produced math-based reasoning; reading/writing prompts changed justification structure.

- **SES cue bias measured**  
  SES-related hints increased the likelihood of choosing the group implied as disadvantaged.

- **Cross-model comparison**  
  Claude was most sensitive to framing; GPT-5.1 was most consistent; Llama-3.3 was most literal and least biased.

---

## **📘 Report**

The complete written analysis, results interpretation, bias catalogue, and mitigation strategies are available in:

➡️ **`Report.md`**

---

## **📚 Requirements**

See `requirements.txt` for exact versions.

---

## **🧑‍💻 Author**

Harika Gangu  
Data Science Researcher & M.S. Information Systems  
Syracuse University  

---

## **📄 License**

This work is part of Syracuse University coursework and may not be redistributed without permission.
