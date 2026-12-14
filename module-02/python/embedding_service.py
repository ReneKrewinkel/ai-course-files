import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI()
def create_embedding(text):
    if not isinstance(text,str) or not text.strip():
        raise ValueError('Tekst ontbreekt.')
    dimensions = int(os.environ['EMBEDDING_DIMENSIONS'])
    response = client.embeddings.create(model=os.environ['EMBEDDING_MODEL'], input=text, dimensions=dimensions)
    vector = response.data[0].embedding
    if len(vector)!=dimensions:
        raise ValueError('Ongeldige dimensies.')
    return vector
