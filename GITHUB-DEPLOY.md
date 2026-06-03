# GitHub + Live Demo (Portfolio link)

## Important

| Link type | Works as live app? |
|-----------|-------------------|
| `https://github.com/you/clone-attack-detection` | **No** — code only |
| `http://127.0.0.1:5000` | **Yes** — only on your PC |
| `https://your-app.onrender.com` | **Yes** — anyone can open |

GitHub-la push pannina **source code** link dhaan kidaikkum. Portfolio-la "View Project" click pannumbodhu app run aaganum na **Render** (free) la deploy pannanum.

---

## Step 1 — Push to GitHub

```powershell
cd C:\Users\HP\Projects\clone-attack-detection
git add .
git commit -m "Clone attack detection with RF, NLP and demo samples"
git branch -M main
git remote add origin https://github.com/govika-ef/clone-attack-detection.git
git push -u origin main
```

(Repo create pannunga GitHub-la first — same name use pannalam.)

---

## Step 2 — Free live URL (Render)

1. https://render.com — Sign up (GitHub login OK)
2. **New +** → **Web Service**
3. Connect repo `clone-attack-detection`
4. Settings:
   - **Build:** `pip install -r requirements.txt`
   - **Start:** `gunicorn app:app --bind 0.0.0.0:$PORT`
5. Deploy — 5–10 min wait
6. URL example: `https://clone-attack-detection.onrender.com`

---

## Step 3 — Portfolio-la attach

`premium-3d-portfolio` (or your portfolio) `index.html` CONFIG:

```javascript
{
  id: "clone-attack",
  title: "Clone Attack Detection using Random Forest and NLP",
  liveLink: "https://YOUR-APP.onrender.com",   // Render URL
  githubLink: "https://github.com/govika-ef/clone-attack-detection",
  runType: "web",
}
```

- **githubLink** → code paakurathu
- **liveLink** → browser-la demo run aagum

---

## Demo samples (no extra files needed)

App open pannumbodhu mela **Demo samples** cards varum:

- **Load** — form fill
- **Load & Run** — auto detect + result

File: `data/samples.json` (5 ready-made examples)
