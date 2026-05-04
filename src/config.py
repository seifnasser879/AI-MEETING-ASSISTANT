import os
from dotenv import load_dotenv
import torch
from crewai import LLM
from langchain_cohere.embeddings import CohereEmbeddings
from langchain_cohere.chat_models import ChatCohere

# load envfile 
load_dotenv()
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)


audio_path=os.path.join (BASE_DIR, "audio") # audio folder path 
text_path=os.path.join (BASE_DIR, "text")   # text path folder
index_path=os.path.join (BASE_DIR, "index")  
model_path=os.path.join(BASE_DIR,"models","tiny")
device = -1 # device 
groq_api=os.getenv("groq")
gemeni_api=os.getenv("GEMINI_API_KEY")
cohere_api=os.getenv("cohere_api")
llm = LLM(                                 # LLM for the agents 
    model="groq/llama-3.1-8b-instant",
    temperature=0.1,
    api_key=groq_api
)
chatmodel=ChatCohere(     # chat model for rag 
    temperature=0,
    cohere_api_key=cohere_api
)

embedding_model = CohereEmbeddings(          # embedding model for rag 
                             
    model="embed-english-light-v3.0",
    cohere_api_key=cohere_api
    
)
