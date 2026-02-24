# 🏥 Medical Insurance Cost Predictor

A machine learning application that predicts medical insurance costs for a user based on personal health and demographic information.

---

## 📌 Project Overview

This project builds and deploys a machine learning model that estimates how much a user is likely to pay for medical insurance. By entering details such as age, BMI, smoking status, and region, users can get a predicted insurance cost.

The project covers the full ML pipeline: from data exploration and model training in Jupyter notebooks, to a packaged application ready to run.

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.x
- [uv](https://github.com/astral-sh/uv) (Python package manager)
- Docker (optional)

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/buildwithcycy/medical-insurance-app.git
   cd medical-insurance-app
   ```

2. **Install dependencies**
   ```bash
   uv sync
   ```

3. **Run the app**
   ```bash
   uv run src/medical_insurance_app/main.py
   ```

### With Docker

```bash
docker build -t medical-insurance-app .
docker run medical-insurance-app
```

---

## 🖥️ How to Use

1. Launch the application using the steps above.
2. Enter your details when prompted:
   - Age
   - Sex
   - BMI
   - Number of children
   - Smoking status
   - Region
3. The app will return a **predicted insurance cost** based on your inputs.

---

## 👩🏾‍💻 Author / Contact

**LinkedIn:** [Cynthia Habonimana](https://www.linkedin.com/in/cynthia-habonimana/)
