# 🤖 AI Resume Parser

> An intelligent resume analysis web app that goes beyond keyword matching — using TF-IDF vectorization and K-Means clustering to rank and classify candidates contextually.

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.x-000000?style=flat&logo=flask&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=flat&logo=scikit-learn&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)

---

## 📌 Overview

Traditional ATS (Applicant Tracking Systems) fail because they rely on exact keyword matches — candidates who stuff their resumes with buzzwords rank higher than genuinely qualified ones. This project solves that with an AI-powered parser that understands **context and skill semantics**, not just word frequency.

Built as a **Semester 8 University Internship Project**, it features a clean dark-mode UI and a self-contained Flask backend that works out of the box — no external services required.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎯 **JD Matching** | Paste a job description and get top-N ranked candidates with scores out of 10 |
| 🔍 **Resume Analyzer** | Paste any resume text to get predicted job category, confidence score, and extracted skills |
| 📊 **Skill Extraction** | Detects 50+ tech and domain skills automatically |
| 🧠 **ML Clustering** | Groups similar profiles using K-Means into semantic clusters |
| 📈 **Experience Detection** | Classifies candidates as Entry-Level, Mid-Level, or Senior |
| 📁 **CSV Support** | Drop in a `Resume.csv` from Kaggle to use real data; falls back to built-in dataset otherwise |
| 🌐 **Zero-dependency UI** | Single `index.html` frontend — no npm or build step needed |

---

## 🗂️ Project Structure

```
ai-resume-parser/
├── app.py          # Flask backend — ML model, API routes, embedded UI
├── index.html      # Standalone frontend (connects to localhost:5000)
├── Resume.csv      # (Optional) Kaggle resume dataset
└── README.md
```

> **Note:** `app.py` includes a built-in sample dataset of 30 resumes across 15+ categories, so the app runs fully without `Resume.csv`.

---

## ⚙️ Tech Stack

- **Backend:** Python, Flask, Flask-CORS
- **ML / NLP:** scikit-learn (TF-IDF, K-Means, Cosine Similarity), NumPy, Pandas
- **Frontend:** Vanilla HTML/CSS/JS — no framework required
- **Dataset:** [Kaggle Resume Dataset](https://www.kaggle.com/datasets/gauravduttakiit/resume-dataset) *(optional)*

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ai-resume-parser.git
cd ai-resume-parser
```

### 2. Install dependencies

```bash
pip install flask flask-cors pandas numpy scikit-learn
```

### 3. (Optional) Add the Kaggle dataset

Download `Resume.csv` from [Kaggle](https://www.kaggle.com/datasets/gauravduttakiit/resume-dataset) and place it in the project root. If not present, the app uses its built-in sample data automatically.

### 4. Run the server

```bash
python app.py
```

### 5. Open the app

```
http://localhost:5000
```

Or open `index.html` directly in your browser (it connects to the running Flask server).

---

## 🔌 API Reference

All endpoints return JSON.

### `GET /api/stats`
Returns total resume count, number of categories, and category distribution.

### `POST /api/match`
Matches a job description against the resume database.

**Request body:**
```json
{
  "job_description": "We need a Python developer with Django, REST API...",
  "top_n": 5
}
```

**Response:**
```json
{
  "results": [
    {
      "rank": 1,
      "category": "Python Developer",
      "score": 8.7,
      "cluster": 2,
      "experience_level": "Mid-Level",
      "top_skills": ["python", "django", "rest api", "postgresql"],
      "preview": "Python developer Django Flask REST API..."
    }
  ],
  "jd_skills": ["python", "django"],
  "total_analyzed": 30
}
```

### `POST /api/analyze`
Analyzes a single resume and predicts its job category.

**Request body:**
```json
{
  "resume_text": "Experienced data scientist with pandas, numpy, TensorFlow..."
}
```

**Response:**
```json
{
  "predicted_category": "Data Science",
  "confidence": 8.4,
  "experience_level": "Mid-Level",
  "extracted_skills": ["python", "tensorflow", "pandas", "numpy"],
  "top_matching_categories": [
    { "category": "Data Science", "score": 8.4 },
    { "category": "Machine Learning", "score": 6.1 }
  ],
  "word_count": 142,
  "skill_count": 4
}
```

### `GET /api/categories`
Returns a sorted list of all resume categories in the dataset.

---

## 🧠 How the ML Pipeline Works

```
Raw Resume Text
      │
      ▼
Text Preprocessing
  (lowercase, remove URLs, punctuation, stopwords)
      │
      ▼
TF-IDF Vectorization
  (max 3000 features, unigrams + bigrams)
      │
      ▼
K-Means Clustering
  (groups semantically similar profiles)
      │
      ▼
Cosine Similarity Scoring
  (compares JD vector against all resume vectors)
      │
      ▼
Ranked Candidates (scored 0–10)
```

The system understands that *"managed team"* and *"supervised staff"* represent the same leadership skill — something a keyword matcher would miss entirely.

---

## 📊 Supported Job Categories

The built-in dataset covers 15+ categories including:

`Data Science` · `Python Developer` · `Java Developer` · `Machine Learning` · `AI Engineer` · `Web Developer` · `Full Stack Developer` · `DevOps Engineer` · `Cloud Engineer` · `Android Developer` · `iOS Developer` · `NLP Engineer` · `Data Analyst` · `Cybersecurity` · `HR` · `Sales` · `Accountant`

---

## 🛠️ Customization

**Expand the skills database** — edit the `SKILLS_DB` list in `app.py` to add domain-specific skills.

**Change cluster count** — modify `n_clusters` in `app.py` (default: 8, capped at unique category count).

**Use your own dataset** — any CSV with `Category` and `Resume` columns works. Place it as `Resume.csv` in the project root.

---

## 🙋 FAQ

**Does it work without the Kaggle dataset?**  
Yes. A built-in sample dataset of 30 resumes is included and used automatically.

**Can I deploy this?**  
Yes — set `debug=False` in `app.py` and deploy to any platform that supports Python (Render, Railway, Heroku, etc.).

**Why no NLTK?**  
To keep setup simple — the app uses a custom stopwords list and regex-based preprocessing that requires zero NLTK downloads.

---

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgements

- [Kaggle Resume Dataset](https://www.kaggle.com/datasets/gauravduttakiit/resume-dataset) by Gaurav Dutta
- [scikit-learn](https://scikit-learn.org/) for the ML backbone
- Built as part of a Semester 8 University Internship Project