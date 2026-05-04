🤖 AI Meeting Assistant

An AI-powered backend system that processes meeting audio, extracts transcripts, and generates structured summaries using LLM-based agents.

It is built with a modular architecture using FastAPI-style routing, AI agents, and preprocessing pipelines for scalable meeting intelligence.

📁 Project Structure
AI-MEETING-ASSISTANT/
│
├── audio/                  # Uploaded meeting audio files
├── text/                   # Raw and processed transcripts
├── index/                  # Vector index / embeddings (RAG storage)
├── models/                 # ML models or embeddings configs
│
├── src/
│   ├── agents/
│   │   ├── Extractor_agent.py     # Extracts key insights from transcripts
│   │   └── summerizer_agent.py    # Generates structured summaries
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── chat.py               # Chat API endpoints
│   │   └── pipeline.py           # Pipeline routes (end-to-end processing)
│   │
│   ├── __init__.py
│   ├── app.py                    # Core app setup
│   ├── chatbot.py                # Chat logic layer
│   ├── config.py                 # Configuration & environment setup
│   ├── main.py                   # Entry point
│   ├── pipeline.py               # Main processing pipeline
│   ├── preprocessor.py           # Audio/text preprocessing
│   └── text_preparator.py       # Chunking & text formatting
│
├── .env                          # Environment variables
├── .env.example                  # Example env file
├── .gitignore
├── README.md
└── requirements.txt
🚀 Features
🎙️ Audio Processing
Upload and manage meeting audio files
Preprocess audio for transcription-ready format
🧠 AI Agents
Extractor Agent → extracts key points, actions, and decisions
Summarizer Agent → generates structured meeting summaries
🔁 Full Pipeline
Audio → Text → Chunking → AI Processing → Summary Output
💬 Chat Interface (Optional Module)
Query meeting content using chatbot-style interface
📦 Modular Design
Separate agents, routes, and pipeline layers
Easy to extend or replace AI models
⚙️ Tech Stack
Python
FastAPI-style backend architecture
LLMs / AI Agents (CrewAI or custom)
Text processing pipelines
Vector storage (index folder for RAG)
🧠 System Flow
Upload audio → audio/
Preprocess audio → preprocessor.py
Convert to text → text/
Chunk & prepare → text_preparator.py
Run AI agents:
Extractor Agent → key insights
Summarizer Agent → final structured output
Store results → index/ or response
▶️ How to Run
1. Install dependencies
pip install -r requirements.txt
2. Setup environment
cp .env.example .env

Fill required API keys and configs.

3. Run application
python src/main.py
🔌 API Modules
Chat Endpoint

Handles conversation with meeting context:

src/routes/chat.py
Pipeline Endpoint

Runs full meeting processing flow:

src/routes/pipeline.py
🧩 Core Components
🧠 Agents
Extractor_agent.py → extracts structured insights
summerizer_agent.py → generates final summary
🔄 Pipeline
pipeline.py → connects all processing stages
⚙️ Preprocessing
preprocessor.py → cleans audio/text input
text_preparator.py → chunks long transcripts
📦 Environment Variables

Example .env:

OPENAI_API_KEY=your_key_here
MODEL_NAME=gpt-4
📊 Output Example
{
  "summary": "Team discussed project timeline and budget.",
  "decisions": [
    "Increase development team size"
  ],
  "action_items": [
    "Ahmed to update roadmap",
    "Sara to review budget proposal"
  ]
}
