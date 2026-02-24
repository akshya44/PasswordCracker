<div align="center">
  <h1>B.Tech Final Year Project Report</h1>
  <h2>Hybrid Password Risk Assessment System Using Entropy and Machine Learning</h2>
  <p><b>Course:</b> Bachelor of Technology (B.Tech)</p>
</div>

---

## 1. Abstract
Passwords remain the dominant authentication mechanism across digital systems, yet weak password practices continue to contribute significantly to security breaches. Traditional password strength meters rely primarily on rule-based checks and theoretical entropy calculations, which inherently assume uniform randomness in character selection. However, human-generated passwords often follow predictable structural and behavioral patterns (such as dictionary words appended with sequential numbers like `Password123!`), leading to a dangerous overestimation of strength by entropy-only models. 

This project designs, implements, and evaluates a **Hybrid Password Risk Assessment System**. By integrating theoretical Shannon entropy evaluation with structural feature analysis and supervised Machine Learning (ML) classifiers (Logistic Regression and Random Forest), the system drastically improves the accuracy of practical password risk estimation and provides an actionable software tool built on PyQt6.

## 2. Introduction & Problem Statement
Currently deployed password meters largely function on simple rule-sets (e.g., "must contain 1 uppercase, 1 number"). When evaluating string complexity, they compute mathematical *Space Entropy* ($H = L \times \log_2(N)$). 

### The Flaw of Pure Entropy
A password like `k9D#v2@Qa!` and `Welcome123!` both satisfy complexity rules and have similar lengths and character pools. Entropy meters will grade both as **Strong**. However, a modern dictionary or hybrid cracking attack will crack `Welcome123!` instantaneously because it relies on grammatical structure humans predictably favor. 

**Objective:** To design a data-driven evaluation approach that recognizes human structural predictability, penalizes it, and outputs a concrete, synthesized heuristic risk score.

## 3. System Architecture & Methodology

The methodology is pipelined into four chronological stages:

### 3.1 Structural Feature Extraction
The core engine (`src/features.py`) parses a plaintext string into a unified vector of 10 structural features:
1. **Length**: Total character count.
2. **Frequency Entropy**: Shannon's mathematical entropy ($H = -\sum p \log_2(p)$).
3. **Space Entropy**: Pool-based boundary limitations.
4. **Distributions (x4)**: The exact cardinality of uppercase, lowercase, digits, and special characters.
5. **Repetitions**: Detection of sequential duplicate characters (`aa`, `11`).
6. **Sequential Patterns**: Detection of standard QWERTY sequences (`qwerty`) and numeric runs (`123`, `987`).
7. **Unique Characters**: Distinct symbols utilized.

### 3.2 Dataset Generation and Ground Truth
A structured Python script (`src/data_prep.py`) generated a dataset of **10,640 unique passwords**. To ensure the ML models were not learning biased rules, the dataset was strictly labeled (Weak/Medium/Strong) using the `zxcvbn` library's crack-time estimators, forming the ground truth target variable (`y`).

### 3.3 Supervised Machine Learning
A traditional 80/20 train-test split was applied. Two classifiers were deployed:
1. **Logistic Regression**: To establish an interpretable linear baseline. 
2. **Random Forest Classifier**: To capture highly non-linear relationships (e.g., high length but high sequential counts). 

### 3.4 Hybrid Interface
The application integrates these models into a PyQt6 Graphical User Interface (`src/gui.py`), functioning as a real-time risk dashboard capable of displaying discrepancies between the ML engine and traditional mathematical evaluations.

## 4. Evaluation and Results

The classification models were tested rigorously on the 20% validation split. Their performance was compared directly against an "Entropy-Only" control logic (where $H < 40$ is Weak, $40 < H < 70$ is Medium, $H > 70$ is Strong).

### 4.1 Comparative Metrics
*Table 1: Macro-Averaged Performance Metrics against 2,128 test passwords.*

| Model Architecture | Accuracy | Precision | Recall | F1-Score |
| :--- | :---: | :---: | :---: | :---: |
| **Entropy-Only Baseline** | $70.01\%$ | $71.42\%$ | $64.30\%$ | $0.6490$ |
| **Logistic Regression (ML)** | $97.04\%$ | $96.61\%$ | $97.36\%$ | $0.9695$ |
| **Random Forest (ML)** | $\mathbf{98.12}\%$ | $\mathbf{97.79}\%$ | $\mathbf{98.31}\%$ | $\mathbf{0.9803}$ |

### 4.2 Error Analysis
As demonstrated, the **Random Forest** algorithm drastically outperformed the traditional mathematical baseline by $28.1\%$. The confusion matrices generated in the evaluation pipeline (`cm_rf.png`, `cm_entropy.png`) prove that traditional entropy models overwhelmingly supply "False Positives" for Strong passwords—misclassifying structurally predictable passwords as secure. The Random Forest model eliminated this heuristic bias.

## 5. Software Deliverable
The ultimate artifact is the `main.py` PyQt6 application. The interface provides:
- Live analysis of all 10 grammatical features.
- Color-coded risk bars and dual-reporting (ML vs Entropy).
- An **Actionable Recommendation Engine** that actively suggests missing structural elements (e.g., *“Add numeric digits”*, *“Avoid keyboard sequences like 123”*) directly targeting the weaknesses found by the feature extraction module.

## 6. Conclusion
The implementation of this hybrid password assessment system proves conclusively that reliance on mathematical entropy alone is a security vulnerability. By orchestrating structural feature extraction with robust Machine Learning classifiers, the application provides an incredibly accurate representation of practical computational risk, effectively defending users against modern dictionary cracking techniques. 

### Future Scope
Future implementations could integrate Neural Networks (LSTM) for native sequence processing or connect directly to "Have I Been Pwned" API topologies to test dictionary frequency natively.
