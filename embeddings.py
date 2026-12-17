"""Optional hosted embeddings. Needs packages, API keys and model names."""
import os


def openai_vector(text):
    from openai import OpenAI
    client = OpenAI(timeout=30, max_retries=1)
    result = client.embeddings.create(
        model=os.environ["OPENAI_EMBED_MODEL"], input=text)
    return result.data[0].embedding


def gemini_vector(text):
    from google import genai
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    result = client.models.embed_content(
        model=os.environ["GEMINI_EMBED_MODEL"], contents=text)
    return result.embeddings[0].values
