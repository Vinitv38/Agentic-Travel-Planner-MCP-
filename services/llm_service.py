from groq import Groq
import instructor
from config import GROQ_API_KEY

client = instructor.from_groq(Groq(api_key=GROQ_API_KEY))

def call_llm(model: str, messages: list, response_model):
    return client.chat.completions.create(
        model=model,
        messages=messages,
        response_model=response_model
    )
