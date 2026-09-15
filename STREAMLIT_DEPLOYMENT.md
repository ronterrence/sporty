# Streamlit Deployment Guide

## Overview

This app is now a **Streamlit web application** and can be deployed with zero infrastructure costs using **Streamlit Cloud**.

## Prerequisites

- GitHub account
- Repository pushed to GitHub (`ronterrence/sporty`)
- Streamlit account (free at [streamlit.io](https://streamlit.io))

## Quick Start: Deploy to Streamlit Cloud

### 1. Push your code to GitHub
```bash
git add -A
git commit -m "Convert to Streamlit app"
git push origin main
```

### 2. Create a Streamlit Cloud account
Visit [share.streamlit.io](https://share.streamlit.io) and sign up with your GitHub account.

### 3. Deploy the app
1. Click "New app"
2. Select your GitHub repository: `ronterrence/sporty`
3. Set the main file path: `streamlit_app.py`
4. Click "Deploy"

That's it! Your app will be live within minutes at a URL like:
```
https://sporty-<randomstring>.streamlit.app
```

### 4. Share the link
Anyone can now access your app via web browser—no CLI needed.

---

## Local Development

### Install dependencies
```bash
pip install -r requirements.txt
```

### Run locally
```bash
streamlit run streamlit_app.py
```

The app opens at `http://localhost:8501`.

---

## Alternative: Docker Deployment

If you prefer Docker over Streamlit Cloud:

### 1. Create `Dockerfile`
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### 2. Build and run
```bash
docker build -t sporty-kids .
docker run -p 8501:8501 sporty-kids
```

Visit `http://localhost:8501`.

### 3. Deploy to cloud (e.g., Render, Railway, Heroku)
- Push Docker image to container registry
- Link your GitHub repo to your hosting platform
- Platform auto-deploys on push

---

## File Structure

```
sporty/
├── streamlit_app.py          ← Main web app entry point
├── requirements.txt           ← Dependencies
├── guidance.py                ← Data model (unchanged)
├── service.py                 ← Business logic (unchanged)
├── repository.py              ← JSON loading (unchanged)
├── renderers.py               ← Formatting (unchanged)
├── nutrition.json             ← Data source (unchanged)
├── sporty_kids_v1.py          ← Old CLI (kept for reference)
├── logging_config.py          ← Logging setup
└── tests/                     ← Unit tests
```

---

## What Changed

- **New**: `streamlit_app.py` — web interface
- **New**: `requirements.txt` — Streamlit dependency
- **Unchanged**: All business logic modules remain the same
- **Kept**: Original CLI (`sporty_kids_v1.py`) available if needed

---

## Testing

Tests still work on all modules:
```bash
python -m unittest discover -s tests
```

---

## Features

✅ Interactive age input  
✅ Instant guidance display  
✅ Mobile-friendly UI  
✅ Cached data loading (fast)  
✅ Color-coded sections  
✅ Responsive layout  
✅ Error handling with helpful messages  

---

## Troubleshooting

**App won't start locally**
```bash
pip install --upgrade streamlit
streamlit run streamlit_app.py
```

**Module not found on Streamlit Cloud**
- Ensure all `.py` files are in repo root
- Check `requirements.txt` lists all dependencies
- Redeploy from Streamlit Cloud dashboard

**Missing `nutrition.json`**
- Ensure `nutrition.json` is in repo root
- Verify it's not in `.gitignore`

---

## Next Steps

1. ✅ Install dependencies locally
2. ✅ Test `streamlit run streamlit_app.py`
3. ✅ Commit & push to GitHub
4. ✅ Deploy to Streamlit Cloud
5. ✅ Share link with users

---

## Support

For Streamlit issues: [docs.streamlit.io](https://docs.streamlit.io)  
For deployment help: [Streamlit Community](https://discuss.streamlit.io)
