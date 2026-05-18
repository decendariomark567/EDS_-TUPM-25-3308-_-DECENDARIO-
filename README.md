# Engineering Data Systems Pipeline (EDS) — LLM Performance Analytics
Technological University of the Philippines - Manila College of Engineering | Electronics Engineering Department** ---

## 📋 Project Overview
[cite_start]This project establishes a production-grade Python data science pipeline to ingest, clean, analyze, and visualize real-world engineering metrics[cite: 6]. [cite_start]Based on the assignment formula for the course final project, this implementation maps directly to Pillar 8: AI Model Performance Metrics**, tracking Topic AIP-01: Inference Latency Spikes** using the comprehensive language model performance tracker dataset[cite: 29, 133]. 

[cite_start]The underlying pipeline architecture is built using modular functions and object-oriented paradigms to automate the detection of missing values, drop duplicate records, and fix corrupted data types without system interruption[cite: 47, 49, 52]. [cite_start]The engineering analysis applies descriptive statistics, structural distribution parameters, and cross-correlative models using NumPy vectors to explain the physical performance bounds of transformer implementations[cite: 50, 56, 57].

### 👤 Student & Topic Identity
* Student Name: Mark Decendario
* ID Number: TUPM-25-3308
* [cite_start]Course & Section: BSECE (Bachelor of Science in Electronics Engineering) 
* [cite_start]Assigned Topic Code: AIP-01 (Inference Latency Spikes / LLM Performance Metrics) [cite: 29, 133]
* [cite_start]Reporting Standard: IEEE Two-Column Research Format (Minimum 6 Pages) [cite: 4, 14]

---

## 🛠️ System Requirements & Environment

### 1. Hardware & Frameworks
* Interpreter Environment: Python 3.8 or higher installed on your system.
* Workspace Software: Visual Studio Code (VS Code) with the official Python extension pack enabled.
* Network Connectivity: Active connection required during the baseline launch to process automatic package resolution.

### 2. Core Technical Libraries
[cite_start]The program features a pre-execution bootstrap sequence that dynamically verifies and auto-installs missing dependencies. The stack utilizes:
* [cite_start]`pandas` & `numpy` — Employed for high-performance vectorized mathematical modifications, array sorting, and index parameter operations[cite: 50, 51].
* [cite_start]`matplotlib` & `seaborn` — Used to generate publication-grade distribution plots, range tracking boundaries, and parameter correlation heatmaps.
* [cite_start]`plotly` & `nbformat` — Utilized to build and output interactive, web-ready multi-frame timeline animations.

### 3. Repository File Architecture
[cite_start]To mirror real-world software engineering practices, this workspace strictly maintains the mandated directory structure[cite: 83, 84]:
```text
EDS_TUPM-25-3308_Decendario/
├── data/
│   ├── dataset_original.csv     # Read-only raw source database tracker
│   └── dataset_cleaned.csv      # Outlier-filtered and engineered target data
├── outputs/
│   ├── static_1_intelligence_distribution.png
│   ├── static_2_cost_boxplot.png
│   ├── static_3_correlation_heatmap.png
│   ├── animation_1_intelligence_vs_cost.html
│   └── animation_2_provider_growth.html
├── main.py                     # Primary modular execution codebase pipeline
├── requirements.txt            # System dependencies list
└── README.md                   # Project description and run instructions