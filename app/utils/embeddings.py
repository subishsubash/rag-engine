import os
from google import genai
from app.config.config import settings
from google.genai import types
from langchain_core.embeddings import Embeddings



def get_embedder(model_name: str = None):
    if settings.LLM_MODEL_ID != "GEMINI":
        raise ValueError("Gemini embeddings selected but LLM_MODEL_ID is not GEMINI")

    if not settings.GOOGLE_API_KEY:
        raise ValueError("GOOGLE_API_KEY not set")

    client = genai.Client(api_key=settings.GOOGLE_API_KEY)

    class GeminiEmbedder(Embeddings):
        def embed_documents(self, texts):
            embeddings = []
            for text in texts:
                response = client.models.embed_content(
                    model="gemini-embedding-001",
                    contents=text,
                    config=types.EmbedContentConfig(task_type="RETRIEVAL_DOCUMENT")
                )
                embeddings.append(response.embeddings[0].values)
            return embeddings

        def embed_query(self, text):
            response = client.models.embed_content(
                model="gemini-embedding-001",
                contents=text,
                config=types.EmbedContentConfig(
                    task_type="RETRIEVAL_QUERY"
                )
            )
            return response.embeddings[0].values
         # This prevents "object is not callable"
        
        def __call__(self, text):
            return self.embed_query(text)
    
    return GeminiEmbedder()
