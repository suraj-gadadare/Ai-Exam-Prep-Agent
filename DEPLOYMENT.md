# 🚀 Deployment Guide

## Streamlit Cloud Deployment

### Steps:

1. **Push to GitHub**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin <your-repo-url>
git push -u origin main
```

2. **Deploy on Streamlit Cloud**
- Go to [share.streamlit.io](https://share.streamlit.io)
- Click "New app"
- Select your repository
- Set main file: `app.py`
- Click "Deploy"

3. **Add Secrets (Optional)**
- Go to App Settings → Secrets
- Add API key configuration if needed

---

## HuggingFace Spaces Deployment

### Steps:

1. **Create Space**
- Go to [huggingface.co/spaces](https://huggingface.co/spaces)
- Click "Create new Space"
- Select "Streamlit" as SDK

2. **Upload Files**
```bash
git clone https://huggingface.co/spaces/<username>/<space-name>
cd <space-name>
# Copy all project files
git add .
git commit -m "Add exam prep agent"
git push
```

3. **Configure**
- Ensure `requirements.txt` is present
- Space will auto-build and deploy

---

## Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app.py

# Access at http://localhost:8501
```

---

## Environment Variables

For production, consider using environment variables for API keys:

```python
import os
api_key = os.getenv('GEMINI_API_KEY')
```

Add to Streamlit secrets:
```toml
# .streamlit/secrets.toml
GEMINI_API_KEY = "your-key-here"
```

---

## Performance Tips

- Use `@st.cache_data` for expensive operations
- Implement session state for user data
- Optimize PDF generation for large content
- Add rate limiting for API calls

---

## Troubleshooting

**Issue**: API key not working
- Verify key is correct
- Check API quota limits

**Issue**: PDF generation fails
- Ensure FPDF is installed
- Check content encoding

**Issue**: Slow generation
- Reduce syllabus size
- Use shorter prompts
- Check internet connection
