<div align="center">
  <img src="https://img.icons8.com/color/96/000000/shield.png" alt="Logo">
  <h1>PassGuard AI: Hybrid Password Risk Assessment</h1>
  <h3>B.Tech Final Year Project</h3>
</div>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" />
  <img src="https://img.shields.io/badge/scikit_learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=FastAPI&logoColor=white" />
</p>

---

## 📌 Project Overview
**PassGuard AI** is a next-generation password strength evaluator. It abandons traditional, flawed mathematical entropy meters that simply measure character length and types. Instead, it utilizes a **Random Forest Machine Learning model** to analyze human phonetic and behavioral structures, detecting predictable dictionary patterns and sequential weaknesses (e.g., `Password123!`).

The architecture is a **Full-Stack, distributed Web Application** designed specifically for a 4-member B.Tech project team.

## 👥 Team & Architecture Split
To demonstrate modular software engineering principles, the application consists of four distinct domains:

1. **Member 1 (Data Analyst):** `src/model_training.py`
   * Mined dataset, defined the 10 core structural extraction features, and trained Scikit-Learn models (Logistic Regression & Random Forest).
2. **Member 2 (Backend Python):** `api/app.py`
   * Wrapped the Machine Learning `rf_model.pkl` in a high-speed Python **FastAPI** REST Server.
3. **Member 3 (Frontend React):** `webapp/src/App.jsx`
   * Built a stunning, interactive client-side dashboard using **React.js** and **Tailwind CSS**.
4. **Member 4 (DevOps/Integration):** `start_fullstack.bat`
   * Seamlessly handled Cross-Origin Resource Sharing (CORS) and configured Cloud Deployment files for Render / Vercel.

## ⚙️ How it Works
1. When a user types a password, the React Frontend immediately issues an HTTP `POST` request to the Python Backend.
2. The Backend script `src/features.py` slices the password into **10 statistical vectors** (Shannon Entropy, Sequences, Repetitions, Case structures).
3. The Random Forest (`rf_model.pkl`) instantly runs inference, detecting if the password is mathematically complex but behaviorally predictable.
4. The React dashboard renders an interactive **Grammatical Matrix** and provides dynamic, colored **Actionable Recommendations**.

## 🚀 How to Run Locally

### The 1-Click Method (Windows)
We built an automated script that spins up the database, API server, and React server simultaneously:

1. Clone this repository.
2. Make sure you have python and node.js installed.
3. Double click the **`start_fullstack.bat`** script.
4. The system will automatically instantiate and open `http://localhost:5173` in your browser.

### Manual Method (Mac / Linux)
**Terminal 1 (Backend ML Engine):**
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn api.app:app --reload --host 0.0.0.1 --port 8000
```

**Terminal 2 (Frontend React):**
```bash
cd webapp
npm install
npm run dev
```

## 📊 Results Summary
The conventional mathematical entropy model achieved a mere **70.01%** accuracy, providing dangerous false-positives for passwords like `qwerty123!`. 

Our Random Forest Engine recorded **98.12% Accuracy** over our labeled dataset, strictly mapping actual human cracking vulnerability over theoretical math space. See `Report.md` for the full academic paper.
