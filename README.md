<div align="center">

# 🧠 BasketIQ

### AI-Powered Market Basket Analysis & Grocery Recommendation Engine

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://docker.com)

*Discover hidden shopping patterns from 3,000+ Indian grocery transactions using the Apriori algorithm, served through a real-time recommendation API and an interactive analytics dashboard.*

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Architecture](#-architecture)
- [Tech Stack](#-tech-stack)
- [Getting Started](#-getting-started)
- [Usage](#-usage)
- [API Reference](#-api-reference)
- [Project Structure](#-project-structure)
- [How the Algorithm Works](#-how-the-algorithm-works)
- [Model Evaluation](#-model-evaluation)

---

## 🔍 Overview

**BasketIQ** is an end-to-end machine learning project that applies **Association Rule Mining** (Apriori algorithm) to real-world grocery transaction data. It:

1. **Trains** on 3,000 Indian grocery transactions to discover item co-occurrence patterns
2. **Validates** rules using an 80/20 train-test split to ensure generalization
3. **Serves** recommendations via a production-grade **FastAPI** REST API
4. **Visualizes** patterns through an interactive **Streamlit** dashboard with Plotly charts

> **Example pattern discovered:**  
> *"Customers who buy `rajma`, `tomatoes`, and `onions` almost always buy `garlic`, `ginger`, and `basmati rice`"* — with **97% confidence** and **60x lift**.

---

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| 🤖 **Smart Recommendations** | Real-time grocery suggestions based on your current basket |
| 📊 **Interactive Analytics** | Plotly-powered charts — top rules, confidence-vs-lift scatter, support distribution |
| 🚀 **REST API** | Production-ready FastAPI backend with automatic OpenAPI docs |
| 🧪 **Model Validation** | Train/test evaluation with confidence drift analysis |
| 🎨 **Premium UI** | Dark-themed Streamlit dashboard with animations and gradient design |
| 🐳 **Docker Ready** | One-command deployment with multi-service container |

---

## 🏗️ Architecture

```
┌──────────────────────────────────────────────────────┐
│                    USER INTERFACE                     │
│              Streamlit Dashboard (:8501)              │
│   ┌──────────┐  ┌──────────────┐  ┌──────────────┐  │
│   │  Basket   │  │  AI Suggest  │  │  Analytics   │  │
│   │  Builder  │  │    Cards     │  │   Charts     │  │
│   └──────────┘  └──────┬───────┘  └──────────────┘  │
│                        │                             │
└────────────────────────┼─────────────────────────────┘
                         │ HTTP POST /recommend
┌────────────────────────┼─────────────────────────────┐
│              FASTAPI BACKEND (:8000)                  │
│                        │                             │
│   ┌────────────────────▼───────────────────────┐     │
│   │          Recommendation Engine             │     │
│   │   (Rule matching via subset intersection)  │     │
│   └────────────────────▲───────────────────────┘     │
│                        │                             │
│   ┌────────────────────┴───────────────────────┐     │
│   │      Association Rules (in memory)         │     │
│   │        Loaded from train_rules.csv         │     │
│   └────────────────────────────────────────────┘     │
│                                                      │
└──────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────┐
│                    ML PIPELINE                        │
│                                                      │
│   Raw CSV ──► Preprocessing ──► Apriori ──► Rules    │
│   (3000 txns)  (One-Hot Enc)   (mlxtend)   (.csv)    │
│                                                      │
│   Rules ──► Train/Test Split ──► Evaluation Report   │
│             (80/20)              (Confidence Drift)   │
└──────────────────────────────────────────────────────┘
```

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **ML Engine** | `mlxtend` (Apriori) | Frequent itemset mining & rule generation |
| **Data** | `pandas` | Data wrangling and transformation |
| **API** | `FastAPI` + `uvicorn` | REST API serving recommendations |
| **Frontend** | `Streamlit` + `Plotly` | Interactive dashboard & visualizations |
| **Validation** | `pydantic` | Request/response schema validation |
| **Container** | `Docker` | Reproducible deployment |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/BasketIQ.git
cd BasketIQ

# 2. Create and activate virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Train the Model

```bash
python main.py
```

This will:
- Load 3,000 transactions from `data/indian_transactions_3000.csv`
- Split into 80% train / 20% test
- Run the Apriori algorithm (min_support=0.015, min_lift=1.2)
- Save rules to `outputs/train_rules.csv`
- Generate evaluation report at `outputs/evaluation_report.csv`

### Run the Application

```bash
# Terminal 1 — Start the API server
uvicorn app:app --reload

# Terminal 2 — Start the Streamlit dashboard
streamlit run streamlit_app.py
```

### Docker (Alternative)

```bash
docker build -t market-analyser .
docker run -p 8000:8000 -p 8501:8501 market-analyser
```

---

## 💻 Usage

1. Open the Streamlit dashboard at `http://localhost:8501`
2. **Add items** to your basket using the search dropdown
3. **View AI suggestions** — the engine finds items frequently bought alongside yours
4. **Click ➕ buttons** to add suggestions directly to your cart
5. Explore the **Analytics** section to understand model behavior

---

## 📡 API Reference

### `GET /`

Health check endpoint.

**Response:**
```json
{
  "status": "online",
  "message": "Market Basket API is running. Send POST requests to /recommend"
}
```

### `POST /recommend`

Get product recommendations based on cart contents.

**Request Body:**
```json
{
  "items": ["onions", "tomatoes", "garlic"],
  "top_n": 3
}
```

**Response:**
```json
{
  "cart": ["onions", "tomatoes", "garlic"],
  "recommendations": ["green chillies", "coriander leaves", "ginger"]
}
```

Interactive API docs are available at `http://localhost:8000/docs` (Swagger UI).

---

## 📁 Project Structure

```
BasketIQ/
├── app.py                  # FastAPI REST API server
├── main.py                 # ML pipeline — train & evaluate
├── streamlit_app.py        # Streamlit dashboard frontend
├── requirements.txt        # Python dependencies
├── Dockerfile              # Container configuration
├── start.sh                # Multi-service startup script
│
├── src/
│   ├── model.py            # Apriori training, rule save/load
│   ├── preprocess.py       # Transaction encoding (One-Hot)
│   ├── recommender.py      # Recommendation engine (rule matching)
│   └── evaluate.py         # Train/test split & evaluation
│
├── data/
│   └── indian_transactions_3000.csv   # Raw transaction dataset
│
└── outputs/
    ├── train_rules.csv          # Generated association rules
    ├── evaluation_report.csv    # Model validation results
    └── association_rules.csv    # Full rule set (all data)
```

---

## 🧮 How the Algorithm Works

### Apriori Algorithm

The **Apriori** algorithm discovers frequent itemsets in transaction data, then generates association rules from them:

1. **Support** — How frequently an itemset appears in all transactions  
   `support(A) = count(A) / total_transactions`

2. **Confidence** — How often a rule is true  
   `confidence(A → B) = support(A ∪ B) / support(A)`

3. **Lift** — How much more likely B is purchased when A is present  
   `lift(A → B) = confidence(A → B) / support(B)`

> A **lift > 1** indicates a meaningful positive association.  
> This project filters for **lift ≥ 1.2** to ensure recommendations are statistically significant.

### Recommendation Logic

```python
for each rule in sorted_rules:
    if rule.antecedents ⊆ user_cart:
        add rule.consequents to recommendations
```

Rules are pre-sorted by `lift` and `confidence`, so the strongest patterns surface first.

---

## 🧪 Model Evaluation

The model is validated using an **80/20 train-test split**:

| Metric | Description |
|--------|-------------|
| **Train Confidence** | How confident the rule is on training data |
| **Test Confidence** | How confident the rule is on unseen test data |
| **Difference** | Confidence drift — smaller = more stable |
| **Test Occurrences** | How many times the rule fired in test data |

Rules with **low confidence drift** are considered the most reliable and generalizable.

---

<div align="center">

**Built using Python, FastAPI, Streamlit, and mlxtend**

</div>
