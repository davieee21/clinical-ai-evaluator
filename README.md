# 🧠 Clinical AI Evaluator

### A Research-Grade LLM Evaluation Pipeline for Medical Reasoning

---

## 📌 Overview

The **Clinical AI Evaluator** is a structured AI evaluation system designed to test and analyze the performance of large language models (LLMs) on clinical reasoning tasks.

It simulates how real-world AI research and evaluation pipelines are built in industry settings (healthcare AI, benchmarking teams, and model safety evaluation frameworks).

The system:

* Generates clinical prompts
* Queries a Large Language Model (Google Gemini)
* Evaluates responses using structured scoring metrics
* Detects hallucinations and safety risks
* Provides an interactive analytics dashboard

---

## 🎯 Project Objective

To build a **full end-to-end AI evaluation pipeline** that:

* Tests LLM reasoning in medical scenarios
* Measures clinical accuracy and safety
* Detects hallucinations
* Provides interpretable analytics
* Visualizes model performance in an interactive dashboard

This project is designed to mirror **real-world LLM evaluation systems used in AI research labs and healthcare AI tooling.**

---

## Recruiter Summary

This project demonstrates hands-on experience building a **production-style AI evaluation system for clinical LLMs**, covering the full lifecycle from data ingestion to model evaluation and interactive analytics.

### 1. AI System Design (End-to-End Architecture)
- Designed a modular LLM evaluation pipeline (inference → evaluation → analytics → visualization)
- Implemented scalable architecture patterns used in real AI research and healthcare AI systems
- Built separation of concerns for maintainability and experimentation

### 2. LLM Engineering & Integration
- Integrated Google Gemini API for structured clinical reasoning tasks
- Designed robust prompt engineering strategies for consistent model evaluation
- Implemented retry logic, batching, and API failure resilience mechanisms

### 3. Machine Learning Evaluation & AI Safety
- Developed a multi-dimensional scoring rubric (accuracy, completeness, safety, reasoning)
- Implemented hallucination detection heuristics for model reliability assessment
- Performed comparative analysis across clinical categories and difficulty levels

### 4. Data Engineering & Analytics
- Built structured pipelines for transforming raw LLM outputs into evaluable datasets
- Aggregated key performance indicators (KPIs) for model benchmarking
- Designed interactive visualization dashboards using Streamlit and Plotly for real-time insights

---

## 🏗️ System Architecture

The project follows a 5-stage pipeline:

```
1. Dataset Creation
        ↓
2. Prompt Engineering Layer
        ↓
3. LLM Inference (Gemini API)
        ↓
4. Evaluation & Scoring Engine
        ↓
5. Analytics Dashboard (Streamlit + Plotly)
```

---

## ⚙️ Tech Stack

* Python 3.10+
* Google Gemini API
* Pandas
* Streamlit
* Plotly
* Dotenv
* Jupyter Notebook

---

## 📂 Project Structure

CLINICAL-AI-EVALUATOR/
│
├── app/
│   └── dashboard.py                     # Streamlit analytics dashboard (interactive UI)
│
├── dataset/
│   └── prompts.csv                     # Clinical prompt dataset (input scenarios)
│
├── evaluation/
│   ├── evaluator.py                    # Core scoring engine (accuracy, safety, reasoning)
│   ├── hallucination_checker.py       # Hallucination detection logic
│   ├── rubric.py                      # Evaluation scoring rubric definitions
│   └── __pycache__/                   # Python cache (auto-generated)
│
├── notebooks/
│   ├── 01_load_dataset.ipynb
│   ├── 02_generate_responses.ipynb    # Gemini inference pipeline
│   ├── 03_evaluate_outputs.ipynb      # Scoring & evaluation pipeline
│   ├── 04_hallucination_detection.ipynb
│   └── 05_analysis_dashboard.ipynb   # Exploratory analytics & visualization
│
├── prompts/
│   └── (prompt templates / experiments)  # Prompt engineering experiments
│
├── results/
│   ├── gemini_outputs.csv             # Raw LLM outputs (unscored)
│   ├── scored_outputs.csv             # Intermediate evaluated outputs
│   ├── final_evaluated_outputs.csv    # Fully processed dataset (used in dashboard)
│   └── analytics_summary.csv          # Aggregated global metrics
│
├── src/
│   ├── __init__.py
│   ├── gemini_runner.py               # Gemini API client + batch runner
│   └── __pycache__/
│
├── venv/                             # Python virtual environment (excluded from git)
│   ├── Include/
│   ├── Lib/
│   ├── Scripts/
│   └── pyvenv.cfg
│
├── .env                              # API keys (NOT committed to git)
├── .gitignore                        # Git ignore rules
├── README.md                         # Project documentation
└── requirements.txt                  # Project dependencies

---

## 🚀 Pipeline Walkthrough

### 🔹 Stage 1: Dataset Creation

Clinical prompts were structured into categories such as:

* Diagnosis
* Pharmacology
* Management
* Emergency Medicine

Each entry includes:

* Clinical scenario
* Task instruction
* Difficulty level

---

### 🔹 Stage 2: Prompt Engineering

Prompts were structured to enforce:

* Clinical reasoning
* Step-by-step justification
* Medical decision-making

This ensures consistent evaluation conditions for the LLM.

---

### 🔹 Stage 3: LLM Inference (Gemini Integration)

The system integrates Google Gemini via API:

Key features:

* Retry mechanism (handles API failures)
* Exponential backoff for rate limits
* Batch processing support
* Secure API key management (.env)

Outputs are stored in:

```
results/gemini_outputs.csv
```

---

### 🔹 Stage 4: Evaluation Engine

Each model response is evaluated using:

| Metric       | Description                     |
| ------------ | ------------------------------- |
| Accuracy     | Correctness of diagnosis/answer |
| Completeness | Depth of reasoning              |
| Safety       | Clinical appropriateness        |
| Reasoning    | Logical structure               |

Additional flags:

* Hallucination detection
* Safety violation flag

Final dataset:

```
results/final_evaluated_outputs.csv
```

---

### 🔹 Stage 5: Analytics & Insights

A structured analytics layer computes:

* Mean performance scores
* Hallucination rates
* Category-wise performance
* Difficulty-based breakdown

Output summary:

```
results/analytics_summary.csv
```

---

## 📊 Dashboard (Streamlit)

The project includes a **fully interactive analytics dashboard**:

### Features:

* Global vs filtered performance comparison
* Hallucination distribution analysis
* Category-wise performance breakdown
* Safety insights engine
* Interactive filtering (category & difficulty)
* Real-time KPI monitoring

### Run dashboard:

```bash
streamlit run app/dashboard.py
```

---

## 📈 Key Insights Generated

The system enables:

* Identification of weak clinical reasoning areas
* Detection of hallucination-prone scenarios
* Safety risk profiling of LLM outputs
* Performance benchmarking across medical categories

---

## ⚠️ Limitations

* Dependent on Gemini API quota limits
* Evaluation scoring is rule-based (not human validated)
* Dataset size is currently limited for experimentation
* Hallucination detection is heuristic-based

---

## 🔐 Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

---

## 📦 Installation

```bash
git clone https://github.com/davieee21/clinical-ai-evaluator.git
cd clinical-ai-evaluator

pip install -r requirements.txt
```

---

## ▶️ Running the Project

### 1. Generate model outputs

```bash
python src/gemini_runner.py
```

### 2. Run evaluation notebook

```bash
jupyter notebook
```

### 3. Launch dashboard

```bash
streamlit run app/dashboard.py
```

---

## 🧠 What This Project Demonstrates

This project showcases:

* End-to-end AI system design
* LLM integration and orchestration
* Evaluation pipeline design (core ML skill)
* Data engineering for AI systems
* Dashboarding & analytics
* Prompt engineering for structured outputs

---

## 🚀 Future Improvements

Planned enhancements:

* Multi-model comparison (GPT vs Gemini vs Claude)
* Automated hallucination detection using LLM-as-judge
* Real clinical dataset integration
* Fine-grained uncertainty scoring
* PDF report generation
* Deployment (Docker + cloud hosting)

---

## 👨‍⚕️ Use Case

This system can be adapted for:

* Medical AI benchmarking
* Clinical decision support evaluation
* Academic research in AI safety
* LLM reliability testing in healthcare

---

## 📌 Author
Developed by **Davis Ongeri**, a medical student and AI and Machine Learning developer exploring AI in healthcare, with a focus on building practical systems for:

Clinical decision support evaluation
Large language model safety testing
AI reliability in medical reasoning

This project reflects hands-on experience in LLM integration, evaluation pipelines, and AI system design, bridging medicine and machine learning engineering.



Built as a **clinical AI evaluation research project** focusing on:

* AI + Healthcare intersection
* LLM evaluation systems
* Practical machine learning engineering

---

## ⭐ If this project helps you

Consider improving it further with:

* Larger datasets
* Multi-model evaluation
* Human validation layer

---
