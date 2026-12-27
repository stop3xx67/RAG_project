from openai import OpenAI
from prompts import RAG_PROMPT
from context_builder import build_context
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()


def get_response(query: str, context: str) -> str:
    text = f"""
    Context:
    {context}

    Question:
    {query}
    """

    response = client.responses.create(
        model='gpt-6-luna',
        input=text,
        instructions=RAG_PROMPT,
        max_output_tokens=1000
        )

    return response.output_text


def get_response_without_rag(query: str) -> str:
    response = client.responses.create(
        model='gpt-6-luna',
        input=query,
        max_output_tokens=1000
        )

    return response.output_text