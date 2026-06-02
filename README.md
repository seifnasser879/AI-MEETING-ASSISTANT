# 📋 AI Meeting Assistant

An intelligent AI-powered application that automates meeting transcription, summarization, action item extraction, and email drafting. Built with FastAPI, Streamlit, CrewAI, and multiple LLM providers.

## 🚀 Features

- **🎙️ Audio Transcription**: Convert meeting audio (YouTube links or file uploads) to text using Whisper
- **📝 Meeting Summarization**: Generate concise summaries using LLMs
- **✅ Action Item Extraction**: Automatically identify and extract action items from meetings
- **🧠 RAG Integration**: Retrieval-Augmented Generation for enhanced context understanding
- **🔄 Multi-LLM Support**: Support for Groq and Cohere APIs
- **📦 Modular Design**: Separate agents, routes, and pipeline layers

## ⚙️ Tech Stack

- **Backend**: FastAPI, Uvicorn
- **Frontend**: Streamlit
- **AI/ML**: CrewAI, LangChain, Transformers, PyTorch
- **Audio Processing**: PyDub, FFmpeg
- **Text Processing**: NumPy, Pandas
- **API Clients**: OpenAI, Cohere, Groq

## 📋 Prerequisites

- Python 3.9+
- Docker & Docker Compose (optional)
- API Keys:
  - Groq API Key (for LLM)
  - Cohere API Key (for embeddings and chat models)
  - OpenAI API Key (optional)
- FFmpeg installed on system

## 📁 Project Structure

```
AI-MEETING-ASSISTANT/
├── src/
│   ├── agents/              # CrewAI agent definitions
│   ├── routes/              # FastAPI route handlers
│   │   ├── chat.py         # Chat API endpoints
│   │   └── pipeline.py     # Pipeline routes
│   ├── app.py              # Streamlit main application
│   ├── main.py             # FastAPI application setup
│   ├── config.py           # Configuration and LLM setup
│   ├── chatbot.py          # Chatbot implementation
│   ├── pipeline.py         # Processing pipeline
│   ├── preprocessor.py     # Audio/text preprocessing
│   └── text_preparator.py  # Text preparation utilities
├── audio/                   # Audio files (generated)
├── text/                    # Transcribed text files (generated)
├── index/                   # Vector indices (generated)
├── models/                  # Model files (downloaded)
├── requirements.txt         # Python dependencies
├── Dockerfile              # Docker image configuration
├── docker-compose.yml      # Docker Compose configuration
├── .env.example            # Environment variables template
└── README.md               # This file
```

## 🔧 Installation

### Option 1: Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/seifnasser879/AI-MEETING-ASSISTANT.git
   cd AI-MEETING-ASSISTANT
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install FFmpeg**
   - **Ubuntu/Debian**: `sudo apt-get install ffmpeg`
   - **macOS**: `brew install ffmpeg`
   - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html)

5. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` with your API keys:
   ```
   GROQ_API_KEY=your_groq_api_key
   COHERE_API_KEY=your_cohere_api_key
   OPENAI_API_KEY=your_openai_api_key
   ```

6. **Run the Streamlit app**
   ```bash
   streamlit run src/app.py
   ```
   
   The app will be available at `http://localhost:8501`

### Option 2: Docker Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/seifnasser879/AI-MEETING-ASSISTANT.git
   cd AI-MEETING-ASSISTANT
   ```

2. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Update `.env` with your API keys

3. **Build and run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

4. **Access the application**
   - Streamlit UI: `http://localhost:8501`
   - FastAPI backend: `http://localhost:8000`
   - API docs: `http://localhost:8000/docs`

## 💻 Usage

### Via Streamlit UI

1. **Start the application**
   ```bash
   streamlit run src/app.py
   ```

2. **Select audio source**:
   - YouTube URL: Provide a YouTube link to download audio
   - Upload File: Upload an MP3, WAV, or M4A file

3. **Choose processing options**:
   - Enable/disable summarization
   - Enable/disable action item extraction

4. **Click "Run Processing"** and wait for results

### Via FastAPI

The FastAPI backend provides REST endpoints for programmatic access. Visit `/docs` for interactive API documentation:

- `POST /pipeline/transcribe` - Transcribe audio files
- `POST /pipeline/summarize` - Summarize text
- `POST /chat` - Chat with the AI assistant

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the root directory:

```
GROQ_API_KEY=your_groq_api_key
COHERE_API_KEY=your_cohere_api_key
OPENAI_API_KEY=your_openai_api_key
```

### LLM Configuration

Edit `src/config.py` to switch between LLM providers:

```python
llm = LLM(
    model="groq/llama-3.1-8b-instant",
    temperature=0.1,
    api_key=groq_api
)
```

Available models:
- **Groq**: `groq/llama-3.1-8b-instant`
- **OpenAI**: `gpt-4`, `gpt-3.5-turbo`

## 🐳 Docker Commands

### Build the image
```bash
docker build -t ai-meeting-assistant .
```

### Run a container
```bash
docker run -p 8501:8501 -p 8000:8000 --env-file .env ai-meeting-assistant
```

### Using Docker Compose
```bash
# Start services
docker-compose up

# Start in background
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f
```

## 🔍 System Flow

1. **Upload audio** → `audio/` folder
2. **Preprocess audio** → `preprocessor.py`
3. **Convert to text** → `text/` folder
4. **Chunk & prepare** → `text_preparator.py`
5. **Run AI agents**:
   - Summarizer Agent → meeting summary
   - Action Item Agent → action items
   - Email Agent → email draft
   - Mailer Agent → send email (optional)
6. **Store results** → return to user

## 🐛 Troubleshooting

### FFmpeg not found
- Ensure FFmpeg is installed and in your system PATH
- Restart terminal/IDE after installation

### API Key errors
- Verify all required API keys are set in `.env`
- Check API key validity and permissions

### Audio processing issues
- Ensure audio file format is supported (MP3, WAV, M4A)
- Check available disk space for large files

### Docker issues
- Ensure Docker daemon is running
- Check Docker logs: `docker-compose logs`

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is open source. See LICENSE file for details.

## 👤 Author

**Seif Nasser** - [GitHub](https://github.com/seifnasser879)

## 💬 Support

For issues, questions, or suggestions, please open an issue on GitHub.

---

**Made with ❤️ for smarter meeting management**
