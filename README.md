# Automated Data Preprocessing Pipeline with Streamlit Web UI

An enterprise-grade, production-ready Python data preprocessing pipeline designed to automate the classic data cleaning, imputation, and feature engineering lifecycle. Built strictly on **Object-Oriented Programming (OOP) principles**, this architecture decouples application logic from data configurations, allowing it to scale effortlessly across diverse enterprise datasets. It features an interactive **Streamlit Web User Interface** for seamless, drag-and-drop end-to-end data processing.

---

## 🚀 Core Features

- **Dynamic Configuration Layer:** Controlled entirely via a central `config.json` file. Change columns, imputation methods, or scaling criteria without ever touching the core Python codebase.
- **Automated Data Cleaning:** Production-grade duplicate record filtering and flexible column removal.
- **Smart Statistical Imputation:** Handles missing data (`NaN` or empty fields) cleanly using dynamic statistical metrics like `mean` or `median`.
- **Robust Feature Engineering:** Automatically implements standard scaling via `StandardScaler` (Mean=0, Variance=1) and converts textual categorical tracking into numeric arrays via One-Hot Encoding.
- **Production Logging & Diagnostics:** Integrated with Python's `logging` module to provide real-time runtime monitoring, warning messages, execution tracing, and error containment.

---

## 🛠️ Tech Stack & Architecture

- **Language:** Python
- **Core Data Handling:** Pandas, NumPy
- **Machine Learning Utilities:** Scikit-Learn (`StandardScaler`)
- **Web Interface Dashboard:** Streamlit
- **Configuration Parsing:** JSON serialization

---

## 📁 Repository Structure

```text
Data-Preprocessing-Pipeline/
│
├── app.py              # Streamlit Web Application interface orchestration
├── pipeline.py         # Main data pipeline core classes and software logic 
├── generate_data.py    # Automation script to generate mock messy enterprise CSVs
├── config.json         # Central configuration layer for system metadata
└── README.md           # Professional project blueprint and documentation
