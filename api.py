from fastapi import FastAPI
from rag_pipeline import rag_pipeline


app = FastAPI()


@app.post('/find_information')
def find_information(query: str):
    return rag_pipeline(query)
