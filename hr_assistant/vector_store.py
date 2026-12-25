"""step 4: store chunks  embedding in FAISS so we can seearch them later """

import os 
from langchain_community.vectorstores import FAISS

from hr_assistant import config
from hr_assistant.embeddings import get_embeddings_model


#build vector store
def build_vector_store(chunks):
    """embed every chunk and build 
    a searchable FAISS index in memory."""
    embeddings_model  = get_embeddings_model()
   
    return FAISS.from_documents(chunks, embeddings_model)

#save vectore store
def save_vector_store(vector_store,path: str = config.VECTOR_STORE_PATH):
    """save the FAISS index to disk.
    so we don't have to rebuild it every time we run the app."""
    vector_store.save_local(path)

def load_vector_store(path : str = config.VECTOR_STORE_PATH):
    """load the previousFAISS index from disk."""
    embedding_model = get_embeddings_model()
    #allow_dangerous_deserialization is safe here because we are loading our own index that we saved to disk.
    #an index that this same app created and saved .
    return FAISS.load_local(path, embedding_model,allow_dangerous_deserialization=True)

   
def vector_store_exists(path: str = config.VECTOR_STORE_PATH) -> bool:
    """check if the FAISS index exists on disk."""
    return os.path.exists(os.path.join(path,"index.faiss"))


def get_retriever(vector_store,k: int = config.TOP_K_RESULTS):
    """TURN a vector store into a  retriever that returns the top-k matching chunks"""

    return vector_store.as_retriever(search_kwargs={"k":k})

