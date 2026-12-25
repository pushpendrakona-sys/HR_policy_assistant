"""all settings for the app live here, in one place"""

import os 
from dotenv import load_dotenv

load_dotenv()



## EN VAR /SECRET

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
JINA_API_KEY = os.getenv("JINA_API_KEY")


##DEFINE PATH - DATA / VECTOR STORE
DATA_FILE_PATH = os.path.join("DATA","HR_policy.txt")


##VECTOR stores
#persistent memory - vectors # 100gb - ingestion
#cloud memory 

VECTOR_STORE_PATH = os.path.join("DATA","faiss_index")

##MODELS
#LLM and EMBIDING MODEL

LLM_MODEL_NAME = "OpenAI/gpt-oss-120b"

EMBEDDING_MODEL_NAME = "jina-embeddings-v2-base-en"

## CHUNK / TEXT SPLITTING CONFING

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

#RETRIVAL RESULTS
TOP_K_RESULTS = 3

#SYSTEM INSTRUCTIONS 
SYSTEM_PROMPT ="""you are a friendly hr assistant .always use search_hr_policy tool to answer questions related to hr policy document.
if the answer is not found in the document , politely tell the user that you don't know the answer and suggest them to contact hr team "instead of guessing."""


def check_api_keys()->None:
    """stop early with a clear message if a required API KEY is missing"""
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing. Please set it in your environment variables.")
    if not JINA_API_KEY:
        raise ValueError("JINA_API_KEY is missing. Please set it in your environment variables.")
    