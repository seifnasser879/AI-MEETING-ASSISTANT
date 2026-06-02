# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Docker & Docker Compose installed
- API keys (Groq and Cohere)

### Local Setup (Without Docker)

```bash
# 1. Clone and setup
git clone https://github.com/seifnasser879/AI-MEETING-ASSISTANT.git
cd AI-MEETING-ASSISTANT

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env and add your API keys

# 5. Run Streamlit app
streamlit run src/app.py
```

**Access at**: http://localhost:8501

---

### Docker Setup (Recommended)

```bash
# 1. Clone repository
git clone https://github.com/seifnasser879/AI-MEETING-ASSISTANT.git
cd AI-MEETING-ASSISTANT

# 2. Configure environment
cp .env.example .env
# Edit .env and add your API keys

# 3. Run with Docker Compose
docker-compose up --build
```

**Access at**:
- Streamlit UI: http://localhost:8501
- FastAPI Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

## 📚 Common Commands

### Docker Commands
```bash
# View logs
docker-compose logs -f streamlit

# View specific service logs
docker-compose logs -f fastapi

# Stop services
docker-compose down

# Restart services
docker-compose restart

# Remove all containers and volumes
docker-compose down -v
```

### Local Development
```bash
# Run FastAPI server
uvicorn src.main:app --reload

# Run Streamlit
streamlit run src/app.py

# Run tests (if available)
pytest tests/
```

---

## 🔧 Configuration

### Required Environment Variables
- `GROQ_API_KEY` - Groq API key (for LLM)
- `COHERE_API_KEY` - Cohere API key (for embeddings)

### Optional Environment Variables
- `OPENAI_API_KEY` - OpenAI API key

---

## 🎯 Usage Workflow

1. **Select audio source**
   - YouTube URL or upload file

2. **Choose processing options**
   - Summarization
   - Action items

3. **Run processing**
   - Click "Run Processing"
   - Wait for results

4. **View outputs**
   - Meeting summary
   - Action items list

---

## 🆘 Troubleshooting

### Issue: API Key Error
- Verify keys in `.env` file
- Check API key validity

### Issue: Audio Processing Failed
- Ensure FFmpeg is installed
- Check file format (MP3, WAV, M4A)

### Issue: Docker Connection Error
- Ensure Docker daemon is running
- Check Docker logs: `docker-compose logs`

### Issue: Streamlit not connecting
- Wait 10-15 seconds for startup
- Check logs: `docker-compose logs streamlit`

---

## 📞 Support

For issues:
1. Check the [main README.md](./README.md)
2. Review [Troubleshooting section](./README.md#-troubleshooting)
3. Open an issue on GitHub

---

**Made with ❤️ for smarter meeting management**
