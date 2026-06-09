# AI Meeting Assistant

An intelligent meeting analysis and knowledge extraction system powered by AI agents. This system processes video/audio content from meetings, transcribes them, summarizes the content, extracts actionable tasks, and provides intelligent Q&A capabilities through a RAG (Retrieval-Augmented Generation) chatbot.

## Features

- **Video/Audio Transcription**: Automatically transcribe meeting videos and audio files using Whisper
- **Meeting Summarization**: Generate comprehensive summaries using AI agents (Llama 3.1 via Groq)
- **Task Extraction**: Automatically extract tasks, action items, and key points from meetings
- **RAG Chatbot**: Ask questions about meeting content with intelligent retrieval-augmented generation using Cohere embeddings
- **Vector Database**: Store and retrieve meeting insights using vector embeddings
- **RESTful API**: Easy-to-use FastAPI endpoints for integration

## Tech Stack

### Backend Framework
- **FastAPI**: Modern, fast web framework for building APIs
- **Uvicorn**: ASGI server for running FastAPI

### AI & LLM
- **Groq**: Fast LLM inference (Llama 3.1 8B model)
- **Cohere**: Embeddings and chat models for RAG
- **CrewAI**: Multi-agent framework for complex tasks
- **LangChain**: Framework for working with language models

### Media Processing
- **Whisper**: Audio transcription
- **FFmpeg**: Audio/video format conversion
- **Pydub**: Audio processing

### Data Processing
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **Transformers**: Pre-trained models support

### Utilities
- **python-dotenv**: Environment variable management
- **Pydantic**: Data validation

## Project Structure

```
AI-MEETING-ASSISTANT/
├── src/
│   ├── main.py                 # FastAPI application entry point
│   ├── config.py              # Configuration and API keys
│   ├── pipeline.py            # Main processing pipeline
│   ├── preprocessor.py        # Audio/video preprocessing
│   ├── text_preparator.py     # Text preparation for RAG
│   ├── chatbot.py             # RAG chatbot implementation
│   ├── agents/
│   │   ├── summerizer_agent.py    # Meeting summarization
│   │   └── Extractor_agent.py     # Task extraction
│   └── routes/
│       ├── pipeline.py        # Pipeline endpoints
│       └── chat.py            # Chatbot endpoints
├── audio/                      # Temporary audio files
├── text/                       # Processed text files
├── index/                      # Vector database index
├── models/                     # Pre-trained models
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── Dockerfile                 # Docker configuration
└── docker-compose.yml         # Docker Compose configuration
```

## Installation

### Prerequisites
- Python 3.9+
- FFmpeg (for audio processing)
- Docker & Docker Compose (optional, for containerized deployment)

### Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/seifnasser879/AI-MEETING-ASSISTANT.git
   cd AI-MEETING-ASSISTANT
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your API keys:
   ```
   groq_api=your_groq_api_key
   cohere_api=your_cohere_api_key
   ```

5. **Run the application**
   ```bash
   cd src
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

## Docker Deployment

### Prerequisites
- Docker 20.10+
- Docker Compose 1.29+ (optional, for docker-compose method)

### Using Docker Compose (Recommended)

1. **Prepare environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```
   
   Required variables:
   ```
   groq_api=your_groq_api_key_here
   cohere_api=your_cohere_api_key_here
   ```

2. **Build and start the application**
   ```bash
   docker-compose up --build
   ```

3. **Access the API**
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc
   - API Base: http://localhost:8000

4. **Stop the services**
   ```bash
   docker-compose down
   ```

5. **View logs**
   ```bash
   docker-compose logs -f web
   ```

### Using Docker CLI

1. **Build the Docker image**
   ```bash
   docker build -t ai-meeting-assistant:latest .
   ```

2. **Create .env file with your credentials**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

3. **Run the container**
   ```bash
   docker run -d \
     --name ai-meeting-assistant \
     -p 8000:8000 \
     --env-file .env \
     -v $(pwd)/audio:/app/audio \
     -v $(pwd)/text:/app/text \
     -v $(pwd)/index:/app/index \
     ai-meeting-assistant:latest
   ```

   On Windows (PowerShell):
   ```powershell
   docker run -d `
     --name ai-meeting-assistant `
     -p 8000:8000 `
     --env-file .env `
     -v ${PWD}/audio:/app/audio `
     -v ${PWD}/text:/app/text `
     -v ${PWD}/index:/app/index `
     ai-meeting-assistant:latest
   ```

4. **Verify the container is running**
   ```bash
   docker ps | grep ai-meeting-assistant
   ```

5. **View container logs**
   ```bash
   docker logs -f ai-meeting-assistant
   ```

6. **Stop the container**
   ```bash
   docker stop ai-meeting-assistant
   docker rm ai-meeting-assistant
   ```

### Docker Volumes

The application uses volumes to persist data:
- `/app/audio` - Temporary audio files
- `/app/text` - Processed text files  
- `/app/index` - Vector database indexes

### Environment Variables in Docker

Instead of using `--env-file`, you can pass variables directly:
```bash
docker run -d \
  -p 8000:8000 \
  -e groq_api="your_key" \
  -e cohere_api="your_key" \
  ai-meeting-assistant:latest
```

## API Endpoints

### Health Check
```bash
curl http://localhost:8000/docs
```

Interactive API documentation available at `/docs` (Swagger UI)

### 1. Pipeline Endpoint
Process a meeting video/audio and extract insights

**POST** `/pipeline`

**Request:**
```json
{
  "url": "https://youtube.com/watch?v=example"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Pipeline executed",
  "summary": "path/to/summary.txt",
  "tasks": "path/to/tasks.csv",
  "vector_db": "path/to/index"
}
```

### 2. Chat Endpoint
Ask questions about processed meeting content

**GET** `/chat?query=What are the main action items?`

**Response:**
```json
{
  "query": "What are the main action items?",
  "answer": "Based on the meeting, the main action items are..."
}
```

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Required API Keys
groq_api=your_groq_api_key_here
cohere_api=your_cohere_api_key_here
```

### API Keys

You'll need to obtain API keys from:
- **Groq**: https://console.groq.com
- **Cohere**: https://cohere.com/api

## Usage Example

### Processing a Meeting

```python
from pipeline import pipeline

# Process a YouTube meeting video
result = pipeline("https://youtube.com/watch?v=meeting_url")

print(result)
# Output:
# {
#     "summary": "path/to/summary.txt",
#     "tasks": "path/to/tasks.csv",
#     "vector_db": "path/to/index"
# }
```

### Using the Chatbot

```python
from chatbot import chatbot_answer

answer = chatbot_answer("What were the key decisions made?")
print(answer)
```

## Pipeline Overview

1. **Video/Audio Preprocessing**: Download and convert media to audio format
2. **Transcription**: Convert audio to text using Whisper
3. **Summarization**: Generate meeting summary using Llama 3.1 agent
4. **Task Extraction**: Extract action items using specialized agent
5. **Vector Indexing**: Create searchable vector embeddings
6. **RAG Chatbot**: Enable intelligent Q&A on meeting content

## Performance Notes

- First run may be slower due to model downloads
- GPU acceleration recommended for faster processing
- Vector database improves query performance over time
- Groq's API provides fast LLM inference

## Troubleshooting

### FFmpeg not found
Install FFmpeg:
- **Ubuntu/Debian**: `sudo apt-get install ffmpeg`
- **macOS**: `brew install ffmpeg`
- **Windows**: Download from https://ffmpeg.org/download.html

### API Key errors
- Verify all required API keys in `.env`
- Check that keys have proper permissions
- Ensure keys haven't expired

### Out of memory
- Use GPU if available (set `DEVICE=0`)
- Process shorter videos
- Increase system RAM

### Slow transcription
- Use GPU acceleration
- Check internet connection
- Verify FFmpeg is installed

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues, questions, or suggestions, please open an issue on GitHub.

## Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- AI powered by [Groq](https://groq.com/) and [Cohere](https://cohere.com/)
- Multi-agent framework by [CrewAI](https://www.crewai.io/)
- Audio transcription by [OpenAI Whisper](https://github.com/openai/whisper)
