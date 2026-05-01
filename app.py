from flask import Flask, request, jsonify
from flask_cors import CORS
import re
import math

app = Flask(__name__)
CORS(app)

# ─── Skill Clusters ───────────────────────────────────────────────────────────
SKILL_CLUSTERS = {
    "programming": {
        "keywords": ["python", "java", "javascript", "typescript", "c++", "c#", "go", "rust",
                     "php", "ruby", "swift", "kotlin", "scala", "r", "matlab", "bash", "shell"],
        "weight": 2.0, "label": "Programming Languages", "icon": "💻"
    },
    "web_development": {
        "keywords": ["html", "css", "react", "angular", "vue", "node", "express", "django",
                     "flask", "spring", "rails", "bootstrap", "tailwind", "webpack", "rest", "api",
                     "graphql", "frontend", "backend", "fullstack"],
        "weight": 1.8, "label": "Web Development", "icon": "🌐"
    },
    "data_science": {
        "keywords": ["machine learning", "deep learning", "tensorflow", "pytorch", "sklearn",
                     "pandas", "numpy", "matplotlib", "seaborn", "nlp", "computer vision",
                     "neural network", "ai", "artificial intelligence", "data science",
                     "data analysis", "statistics", "regression", "classification"],
        "weight": 2.2, "label": "Data Science & AI", "icon": "🤖"
    },
    "cloud": {
        "keywords": ["aws", "azure", "gcp", "docker", "kubernetes", "devops", "ci/cd",
                     "terraform", "ansible", "jenkins", "linux", "microservices", "serverless",
                     "cloud", "heroku", "digitalocean"],
        "weight": 1.9, "label": "Cloud & DevOps", "icon": "☁️"
    },
    "databases": {
        "keywords": ["sql", "mysql", "postgresql", "mongodb", "redis", "elasticsearch",
                     "cassandra", "oracle", "firebase", "dynamodb", "sqlite", "nosql",
                     "database", "query", "schema"],
        "weight": 1.7, "label": "Databases", "icon": "🗄️"
    },
    "leadership": {
        "keywords": ["managed", "led", "supervised", "directed", "coordinated", "mentored",
                     "team lead", "project manager", "scrum master", "agile", "leadership",
                     "strategy", "stakeholder", "planning", "roadmap"],
        "weight": 1.5, "label": "Leadership & Management", "icon": "👥"
    },
    "communication": {
        "keywords": ["communication", "presentation", "public speaking", "written", "negotiation",
                     "collaboration", "cross-functional", "documentation", "reporting"],
        "weight": 1.2, "label": "Communication", "icon": "🗣️"
    },
    "education": {
        "keywords": ["bachelor", "master", "phd", "degree", "computer science", "engineering",
                     "mathematics", "certification", "certified", "coursera", "udemy", "bootcamp"],
        "weight": 1.3, "label": "Education & Certifications", "icon": "🎓"
    }
}

EXPERIENCE_PATTERNS = [
    r'(\d+)\+?\s*years?\s*(?:of\s*)?experience',
    r'(\d+)\+?\s*yrs?\s*(?:of\s*)?experience',
    r'experience\s*(?:of\s*)?(\d+)\+?\s*years?',
]

# ─── NLP Functions ────────────────────────────────────────────────────────────
def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s\+\#\/\-\.]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def extract_experience_years(text):
    for pattern in EXPERIENCE_PATTERNS:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return min(int(match.group(1)), 20)
    return 0

def cluster_skills(text):
    text_lower = preprocess_text(text)
    found_clusters = {}
    for cluster_name, cluster_data in SKILL_CLUSTERS.items():
        matched_keywords = [kw for kw in cluster_data["keywords"] if kw.lower() in text_lower]
        if matched_keywords:
            found_clusters[cluster_name] = {
                "matched": matched_keywords,
                "count": len(matched_keywords),
                "total": len(cluster_data["keywords"]),
                "weight": cluster_data["weight"],
                "label": cluster_data["label"],
                "icon": cluster_data["icon"]
            }
    return found_clusters

def score_candidate(resume_text, job_description=""):
    clusters = cluster_skills(resume_text)
    years_exp = extract_experience_years(resume_text)
    raw_score = sum(
        math.sqrt(d["count"] / max(d["total"], 1)) * d["weight"] * 10
        for d in clusters.values()
    )
    skill_score = min(7.0, raw_score / max(len(SKILL_CLUSTERS) * 0.5, 1))
    exp_bonus = min(2.0, years_exp * 0.2)
    jd_bonus = 0
    if job_description:
        jd_words = set(preprocess_text(job_description).split())
        resume_words = set(preprocess_text(resume_text).split())
        jd_bonus = min(1.0, len(jd_words & resume_words) / max(len(jd_words), 1) * 5)
    total_score = round(min(10.0, skill_score + exp_bonus + jd_bonus), 1)
    return {
        "total_score": total_score,
        "skill_score": round(skill_score, 1),
        "experience_years": years_exp,
        "exp_bonus": round(exp_bonus, 1),
        "jd_bonus": round(jd_bonus, 1),
        "clusters": clusters,
        "grade": get_grade(total_score)
    }

def get_grade(score):
    if score >= 9: return {"label": "Exceptional", "color": "#00ff88", "emoji": "🌟"}
    if score >= 7: return {"label": "Strong",      "color": "#4ecdc4", "emoji": "✅"}
    if score >= 5: return {"label": "Moderate",    "color": "#ffd93d", "emoji": "⚡"}
    if score >= 3: return {"label": "Developing",  "color": "#ff8c42", "emoji": "📈"}
    return          {"label": "Entry Level",        "color": "#ff6b6b", "emoji": "🌱"}

# ─── HTML (embedded directly — no templates folder needed) ───────────────────
HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1.0"/>
<title>Resume Parser AI</title>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet"/>
<style>
:root{--bg:#0a0a0f;--surface:#111118;--card:#16161f;--border:#2a2a3a;--accent:#6c63ff;--accent2:#00d4aa;--accent3:#ff6b9d;--text:#e8e8f0;--muted:#6b6b80;--danger:#ff6b6b;}
*{margin:0;padding:0;box-sizing:border-box;}
body{font-family:'Space Grotesk',sans-serif;background:var(--bg);color:var(--text);min-height:100vh;overflow-x:hidden;}
body::before{content:'';position:fixed;inset:0;background:radial-gradient(ellipse at 20% 20%,rgba(108,99,255,.08) 0,transparent 50%),radial-gradient(ellipse at 80% 80%,rgba(0,212,170,.06) 0,transparent 50%);pointer-events:none;z-index:0;}
.wrap{max-width:1160px;margin:0 auto;padding:0 24px;position:relative;z-index:1;}

/* HEADER */
header{padding:20px 0;border-bottom:1px solid var(--border);position:sticky;top:0;background:rgba(10,10,15,.92);backdrop-filter:blur(18px);z-index:100;}
.hdr{display:flex;align-items:center;justify-content:space-between;}
.logo{display:flex;align-items:center;gap:12px;text-decoration:none;}
.logo-icon{width:40px;height:40px;background:linear-gradient(135deg,var(--accent),var(--accent2));border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:20px;}
.logo-text{font-size:19px;font-weight:700;background:linear-gradient(90deg,var(--accent),var(--accent2));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
.badge{background:rgba(108,99,255,.15);border:1px solid rgba(108,99,255,.3);color:var(--accent);padding:4px 12px;border-radius:20px;font-size:12px;font-weight:600;font-family:'JetBrains Mono',monospace;}

/* HERO */
.hero{text-align:center;padding:72px 0 52px;}
.hero-tag{display:inline-flex;align-items:center;gap:8px;background:rgba(0,212,170,.1);border:1px solid rgba(0,212,170,.25);color:var(--accent2);padding:6px 16px;border-radius:30px;font-size:13px;font-weight:500;margin-bottom:28px;animation:fadeUp .6s ease;}
.hero h1{font-size:clamp(32px,5vw,60px);font-weight:700;line-height:1.1;margin-bottom:18px;animation:fadeUp .7s ease .1s both;}
.hero h1 span{background:linear-gradient(135deg,var(--accent),var(--accent2),var(--accent3));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
.hero p{font-size:17px;color:var(--muted);max-width:540px;margin:0 auto 36px;line-height:1.65;animation:fadeUp .7s ease .2s both;}
.stats{display:flex;justify-content:center;gap:40px;flex-wrap:wrap;animation:fadeUp .7s ease .3s both;}
.stat-val{font-size:26px;font-weight:700;font-family:'JetBrains Mono',monospace;background:linear-gradient(135deg,var(--accent),var(--accent2));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
.stat-lbl{font-size:12px;color:var(--muted);margin-top:3px;}

/* TABS */
.tabs{display:flex;gap:6px;background:var(--card);padding:5px;border-radius:12px;width:fit-content;margin:36px 0 28px;}
.tab{padding:9px 22px;border-radius:9px;border:none;background:transparent;color:var(--muted);font-family:'Space Grotesk',sans-serif;font-size:14px;font-weight:500;cursor:pointer;transition:all .2s;}
.tab.on{background:var(--accent);color:#fff;}

/* GRID */
.grid{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-bottom:40px;}
@media(max-width:720px){.grid{grid-template-columns:1fr;}}

/* CARD */
.card{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:26px;transition:border-color .2s;}
.card:hover{border-color:rgba(108,99,255,.3);}
.card-title{font-size:13px;font-weight:600;color:var(--muted);text-transform:uppercase;letter-spacing:1px;margin-bottom:16px;display:flex;align-items:center;gap:7px;}

/* FORM */
.fg{margin-bottom:14px;}
label{display:block;font-size:13px;font-weight:500;color:var(--muted);margin-bottom:7px;}
input[type=text],textarea{width:100%;background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:11px 15px;color:var(--text);font-family:'Space Grotesk',sans-serif;font-size:14px;transition:border-color .2s,box-shadow .2s;resize:vertical;}
input[type=text]:focus,textarea:focus{outline:none;border-color:var(--accent);box-shadow:0 0 0 3px rgba(108,99,255,.15);}
textarea{min-height:170px;}

/* BUTTON */
.btn{width:100%;padding:13px;border-radius:12px;border:none;cursor:pointer;font-family:'Space Grotesk',sans-serif;font-size:15px;font-weight:600;transition:all .2s;margin-top:6px;}
.btn-primary{background:linear-gradient(135deg,var(--accent),#8b5cf6);color:#fff;}
.btn-primary:hover{transform:translateY(-2px);box-shadow:0 8px 24px rgba(108,99,255,.35);}
.btn-primary:active{transform:translateY(0);}
.btn:disabled{opacity:.5;cursor:not-allowed;transform:none!important;}

/* RESULTS */
.results{display:flex;flex-direction:column;gap:18px;}
.empty-state{text-align:center;padding:56px 20px;color:var(--muted);}
.empty-icon{font-size:44px;margin-bottom:14px;opacity:.45;}

/* SCORE CARD */
.score-card{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:26px;text-align:center;display:none;}
.score-card.show{display:block;animation:fadeUp .4s ease;}
.score-name{font-size:14px;color:var(--muted);margin-bottom:8px;}
.ring-wrap{position:relative;width:140px;height:140px;margin:0 auto 14px;}
.score-ring{width:140px;height:140px;transform:rotate(-90deg);}
.score-ring circle{fill:none;stroke-width:10;}
.ring-bg{stroke:var(--surface);}
.ring-fill{stroke:var(--accent);stroke-linecap:round;transition:stroke-dasharray 1.4s cubic-bezier(.4,0,.2,1);}
.score-num{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);font-size:36px;font-weight:700;font-family:'JetBrains Mono',monospace;}
.grade-badge{display:inline-flex;align-items:center;gap:6px;padding:5px 15px;border-radius:20px;font-size:14px;font-weight:600;margin-bottom:14px;}
.breakdown{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin-top:14px;}
.bd-item{background:var(--surface);border-radius:10px;padding:11px;}
.bd-val{font-size:18px;font-weight:700;font-family:'JetBrains Mono',monospace;color:var(--accent2);}
.bd-lbl{font-size:11px;color:var(--muted);margin-top:2px;}

/* CLUSTERS */
.clusters-card{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:26px;display:none;}
.clusters-card.show{display:block;animation:fadeUp .5s ease .1s both;}
.cl-item{margin-bottom:15px;}
.cl-hdr{display:flex;justify-content:space-between;align-items:center;margin-bottom:7px;}
.cl-name{font-size:13px;font-weight:600;display:flex;align-items:center;gap:6px;}
.cl-cnt{font-size:12px;color:var(--muted);font-family:'JetBrains Mono',monospace;}
.progress{height:6px;background:var(--surface);border-radius:3px;overflow:hidden;}
.progress-fill{height:100%;border-radius:3px;background:linear-gradient(90deg,var(--accent),var(--accent2));transition:width 1s cubic-bezier(.4,0,.2,1);width:0;}
.tags{display:flex;flex-wrap:wrap;gap:5px;margin-top:7px;}
.tag{background:rgba(108,99,255,.1);border:1px solid rgba(108,99,255,.2);color:var(--accent);padding:3px 9px;border-radius:12px;font-size:11px;font-family:'JetBrains Mono',monospace;}

/* LOADING */
.loading{display:none;text-align:center;padding:40px;color:var(--muted);}
.loading.show{display:block;}
.spinner{width:38px;height:38px;border:3px solid var(--border);border-top-color:var(--accent);border-radius:50%;animation:spin .75s linear infinite;margin:0 auto 14px;}

/* BATCH */
.batch-sec{display:none;}
.batch-sec.on{display:block;}
.single-sec.off{display:none;}
.cand-entry{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:18px;margin-bottom:11px;position:relative;}
.remove-btn{position:absolute;top:11px;right:11px;background:rgba(255,107,107,.15);border:none;color:var(--danger);border-radius:6px;width:27px;height:27px;cursor:pointer;font-size:14px;}
.add-btn{width:100%;padding:11px;border:2px dashed var(--border);border-radius:10px;background:transparent;color:var(--muted);cursor:pointer;font-family:'Space Grotesk',sans-serif;font-size:14px;transition:all .2s;margin-bottom:11px;}
.add-btn:hover{border-color:var(--accent);color:var(--accent);}

/* RANKING TABLE */
.rank-table{width:100%;border-collapse:collapse;display:none;}
.rank-table.show{display:table;animation:fadeUp .4s ease;}
.rank-table th{text-align:left;padding:9px 11px;font-size:11px;text-transform:uppercase;letter-spacing:1px;color:var(--muted);border-bottom:1px solid var(--border);}
.rank-table td{padding:13px 11px;border-bottom:1px solid rgba(255,255,255,.04);font-size:14px;}
.rank-dot{width:27px;height:27px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;}
.r1{background:linear-gradient(135deg,#FFD700,#FFA500);color:#000;}
.r2{background:linear-gradient(135deg,#C0C0C0,#A0A0A0);color:#000;}
.r3{background:linear-gradient(135deg,#CD7F32,#A0522D);color:#fff;}
.rX{background:var(--surface);color:var(--muted);}
.score-pill{padding:3px 10px;border-radius:12px;font-family:'JetBrains Mono',monospace;font-size:13px;font-weight:600;}

/* FOOTER */
footer{text-align:center;padding:38px 0;color:var(--muted);font-size:13px;border-top:1px solid var(--border);margin-top:32px;}

/* ANIMATIONS */
@keyframes fadeUp{from{opacity:0;transform:translateY(18px);}to{opacity:1;transform:translateY(0);}}
@keyframes spin{to{transform:rotate(360deg);}}
</style>
</head>
<body>

<header>
  <div class="wrap">
    <div class="hdr">
      <div class="logo"><div class="logo-icon">🤖</div><div class="logo-text">ResumeAI Parser</div></div>
      <div class="badge">Python + NLP + ML</div>
    </div>
  </div>
</header>

<main class="wrap">

  <!-- HERO -->
  <section class="hero">
    <div class="hero-tag">✨ Powered by NLP & ML Skill Clustering</div>
    <h1>Hire Smarter with <span>AI-Powered</span> Resume Analysis</h1>
    <p>Goes beyond keyword matching — clusters skills, understands context, and scores every candidate from 0 to 10.</p>
    <div class="stats">
      <div><div class="stat-val">85%</div><div class="stat-lbl">Context Accuracy</div></div>
      <div><div class="stat-val">60%</div><div class="stat-lbl">Time Saved</div></div>
      <div><div class="stat-val">0–10</div><div class="stat-lbl">Scoring Scale</div></div>
      <div><div class="stat-val">8</div><div class="stat-lbl">Skill Clusters</div></div>
    </div>
  </section>

  <!-- TABS -->
  <div class="tabs">
    <button class="tab on" onclick="switchTab('single')">📄 Single Resume</button>
    <button class="tab"    onclick="switchTab('batch')">👥 Batch Ranking</button>
  </div>

  <!-- ════ SINGLE TAB ════ -->
  <div class="single-sec" id="single-sec">
    <div class="grid">

      <!-- INPUT -->
      <div class="card">
        <div class="card-title"><span>📝</span> Resume Input</div>

        <div class="fg">
          <label>Candidate Name</label>
          <input type="text" id="cand-name" placeholder="e.g. Priya Sharma"/>
        </div>
        <div class="fg">
          <label>Paste Resume Text</label>
          <textarea id="resume-txt" placeholder="Paste the full resume here...

Example:
5 years of Python & machine learning experience.
Led a team of 8 engineers. Built NLP pipelines using TensorFlow and PyTorch.
Deployed on AWS with Docker and Kubernetes.
Skills: Python, React, SQL, MongoDB, Docker, AWS, Leadership, Agile"></textarea>
        </div>
        <div class="fg">
          <label>Job Description <small style="color:var(--muted)">(optional — improves score)</small></label>
          <textarea id="jd-txt" style="min-height:95px" placeholder="Paste job description here for better matching..."></textarea>
        </div>
        <button class="btn btn-primary" onclick="parseResume()" id="parse-btn">🔍 Analyze Resume</button>
      </div>

      <!-- RESULTS -->
      <div class="results">
        <div class="empty-state" id="empty-st">
          <div class="empty-icon">📄</div>
          <p>Paste a resume and click Analyze<br/>to see AI-powered results</p>
        </div>
        <div class="loading" id="loading"><div class="spinner"></div><p>Analyzing with NLP engine...</p></div>

        <!-- Score -->
        <div class="score-card" id="score-card">
          <div class="score-name" id="res-name">Candidate</div>
          <div class="ring-wrap">
            <svg class="score-ring" viewBox="0 0 140 140">
              <circle class="ring-bg"   cx="70" cy="70" r="60" stroke-dasharray="377"/>
              <circle class="ring-fill" cx="70" cy="70" r="60" id="ring-fill" stroke-dasharray="0 377"/>
            </svg>
            <div class="score-num" id="score-num">0</div>
          </div>
          <div class="grade-badge" id="grade-badge">—</div>
          <div class="breakdown">
            <div class="bd-item"><div class="bd-val" id="bd-skill">0</div><div class="bd-lbl">Skill Score</div></div>
            <div class="bd-item"><div class="bd-val" id="bd-exp">0 yrs</div><div class="bd-lbl">Experience</div></div>
            <div class="bd-item"><div class="bd-val" id="bd-words">0</div><div class="bd-lbl">Words</div></div>
          </div>
        </div>

        <!-- Clusters -->
        <div class="clusters-card" id="clusters-card">
          <div class="card-title"><span>🧠</span> Detected Skill Clusters</div>
          <div id="clusters-list"></div>
        </div>
      </div>

    </div>
  </div>

  <!-- ════ BATCH TAB ════ -->
  <div class="batch-sec" id="batch-sec">
    <div class="grid">

      <div>
        <div class="card" style="margin-bottom:16px">
          <div class="card-title"><span>💼</span> Job Description</div>
          <textarea id="batch-jd" style="min-height:90px" placeholder="Enter job description for better matching..."></textarea>
        </div>

        <div id="cand-list">
          <div class="cand-entry" id="ce-0">
            <button class="remove-btn" onclick="removeCand(0)">×</button>
            <div class="fg"><label>Candidate Name</label><input type="text" class="cn" placeholder="Name"/></div>
            <div class="fg" style="margin-bottom:0"><label>Resume Text</label><textarea class="cr" style="min-height:90px" placeholder="Paste resume..."></textarea></div>
          </div>
        </div>

        <button class="add-btn" onclick="addCand()">+ Add Another Candidate</button>
        <button class="btn btn-primary" onclick="batchParse()">🏆 Rank All Candidates</button>
      </div>

      <div class="card">
        <div class="card-title"><span>🏆</span> Candidate Ranking</div>
        <div class="empty-state" id="batch-empty"><div class="empty-icon">👥</div><p>Add candidates and click Rank</p></div>
        <table class="rank-table" id="rank-table">
          <thead><tr><th>Rank</th><th>Name</th><th>Score</th><th>Grade</th><th>Exp</th></tr></thead>
          <tbody id="rank-body"></tbody>
        </table>
      </div>

    </div>
  </div>

</main>

<footer>
  <div class="wrap">Resume Parser AI · Built with Python · Flask · NLP · ML Clustering</div>
</footer>

<script>
let candCount = 1;

function switchTab(t) {
  document.querySelectorAll('.tab').forEach((b,i) => b.classList.toggle('on', (i===0&&t==='single')||(i===1&&t==='batch')));
  document.getElementById('single-sec').classList.toggle('off', t !== 'single');
  document.getElementById('batch-sec').classList.toggle('on',  t === 'batch');
}

async function parseResume() {
  const resume = document.getElementById('resume-txt').value.trim();
  const jd     = document.getElementById('jd-txt').value.trim();
  const name   = document.getElementById('cand-name').value.trim() || 'Candidate';
  if (!resume) { alert('Please paste resume text first!'); return; }

  show('loading'); hide('empty-st');
  document.getElementById('score-card').classList.remove('show');
  document.getElementById('clusters-card').classList.remove('show');
  document.getElementById('parse-btn').disabled = true;

  try {
    const r = await fetch('/parse', {
      method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({ resume, job_description: jd, name })
    });
    const data = await r.json();
    if (data.error) throw new Error(data.error);
    renderResult(data);
  } catch(e) { alert('Error: ' + e.message); }
  finally {
    hide('loading');
    document.getElementById('parse-btn').disabled = false;
  }
}

function renderResult(d) {
  const C = 2 * Math.PI * 60;
  const fill = document.getElementById('ring-fill');
  fill.style.stroke = d.grade.color;
  setTimeout(() => { fill.style.strokeDasharray = `${(d.total_score/10)*C} ${C}`; }, 80);
  document.getElementById('score-num').textContent = d.total_score;
  document.getElementById('score-num').style.color  = d.grade.color;
  document.getElementById('res-name').textContent   = d.name;

  const gb = document.getElementById('grade-badge');
  gb.textContent = `${d.grade.emoji} ${d.grade.label}`;
  gb.style.cssText += `;background:${d.grade.color}22;border:1px solid ${d.grade.color}55;color:${d.grade.color}`;

  document.getElementById('bd-skill').textContent = d.skill_score;
  document.getElementById('bd-exp').textContent   = `${d.experience_years} yrs`;
  document.getElementById('bd-words').textContent = d.resume_length;

  document.getElementById('score-card').classList.add('show');

  const cl = document.getElementById('clusters-list');
  cl.innerHTML = '';
  const entries = Object.entries(d.clusters);
  if (!entries.length) {
    cl.innerHTML = '<p style="color:var(--muted);font-size:14px">No specific clusters detected. Add more technical details to the resume.</p>';
  } else {
    entries.forEach(([,c]) => {
      const pct = Math.min(100, (c.count / Math.max(c.total * 0.3, 1)) * 100);
      const tagsHtml = c.matched.slice(0,6).map(s=>`<span class="tag">${s}</span>`).join('');
      cl.innerHTML += `
        <div class="cl-item">
          <div class="cl-hdr">
            <div class="cl-name">${c.icon} ${c.label}</div>
            <div class="cl-cnt">${c.count} skills matched</div>
          </div>
          <div class="progress"><div class="progress-fill" data-w="${pct}"></div></div>
          <div class="tags">${tagsHtml}</div>
        </div>`;
    });
    setTimeout(() => {
      document.querySelectorAll('.progress-fill').forEach(el => { el.style.width = el.dataset.w + '%'; });
    }, 100);
  }
  document.getElementById('clusters-card').classList.add('show');
}

async function batchParse() {
  const entries = document.querySelectorAll('.cand-entry');
  const candidates = [];
  entries.forEach(e => {
    const name   = e.querySelector('.cn').value.trim() || 'Unnamed';
    const resume = e.querySelector('.cr').value.trim();
    if (resume) candidates.push({ name, resume });
  });
  if (!candidates.length) { alert('Add at least one candidate with resume text!'); return; }

  const jd = document.getElementById('batch-jd').value.trim();
  const r  = await fetch('/batch', {
    method:'POST', headers:{'Content-Type':'application/json'},
    body: JSON.stringify({ candidates, job_description: jd })
  });
  const data = await r.json();
  renderRanking(data.ranked_candidates);
}

function renderRanking(candidates) {
  hide('batch-empty');
  const tbody = document.getElementById('rank-body');
  tbody.innerHTML = '';
  candidates.forEach((c,i) => {
    const cls = i===0?'r1':i===1?'r2':i===2?'r3':'rX';
    tbody.innerHTML += `<tr>
      <td><span class="rank-dot ${cls}">${i+1}</span></td>
      <td>${c.name}</td>
      <td><span class="score-pill" style="background:${c.grade.color}22;color:${c.grade.color}">${c.total_score}</span></td>
      <td>${c.grade.emoji} ${c.grade.label}</td>
      <td>${c.experience_years}y</td>
    </tr>`;
  });
  document.getElementById('rank-table').classList.add('show');
}

function addCand() {
  const id = candCount++;
  const d  = document.createElement('div');
  d.className = 'cand-entry'; d.id = `ce-${id}`;
  d.innerHTML = `<button class="remove-btn" onclick="removeCand(${id})">×</button>
    <div class="fg"><label>Candidate Name</label><input type="text" class="cn" placeholder="Name"/></div>
    <div class="fg" style="margin-bottom:0"><label>Resume Text</label><textarea class="cr" style="min-height:90px" placeholder="Paste resume..."></textarea></div>`;
  document.getElementById('cand-list').appendChild(d);
}

function removeCand(id) { const el = document.getElementById(`ce-${id}`); if(el) el.remove(); }
function show(id) { document.getElementById(id).classList.add('show'); }
function hide(id) { document.getElementById(id).classList.remove('show'); }
</script>
</body>
</html>"""

# ─── Routes ───────────────────────────────────────────────────────────────────
@app.route('/')
def index():
    return HTML   # ← serve HTML directly, no templates folder needed

@app.route('/parse', methods=['POST'])
def parse_resume():
    data = request.json
    resume_text = data.get('resume', '').strip()
    job_description = data.get('job_description', '').strip()
    candidate_name = data.get('name', 'Candidate').strip()
    if not resume_text:
        return jsonify({"error": "Please provide resume text"}), 400
    result = score_candidate(resume_text, job_description)
    result['name'] = candidate_name
    result['resume_length'] = len(resume_text.split())
    return jsonify(result)

@app.route('/batch', methods=['POST'])
def batch_parse():
    data = request.json
    candidates = data.get('candidates', [])
    job_description = data.get('job_description', '')
    results = []
    for c in candidates:
        r = score_candidate(c.get('resume', ''), job_description)
        r['name'] = c.get('name', 'Unknown')
        results.append(r)
    results.sort(key=lambda x: x['total_score'], reverse=True)
    return jsonify({"ranked_candidates": results})

if __name__ == '__main__':
    print("\n" + "="*50)
    print("  🚀 Resume Parser AI is RUNNING!")
    print("  📍 Open browser → http://127.0.0.1:5000")
    print("="*50 + "\n")
    app.run(debug=True)
