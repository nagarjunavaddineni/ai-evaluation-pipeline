import time

from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()

client = OpenAI()


MODELS = [
    "gpt-4.1-mini",
    "gpt-4.1",
    "gpt-5-mini"
]


def run_model(model_name, question):

    print(f"Running {model_name}...")

    start_time = time.perf_counter()

    response = client.responses.create(
        model=model_name,
        input=question
    )

    end_time = time.perf_counter()

    latency = end_time - start_time

    return {
        "model": model_name,
        "response": response.output_text,
        "latency": round(latency, 3)
    }