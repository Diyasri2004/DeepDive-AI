from openai import OpenAI
import os

def generate_summary(transcript):

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    full_text = " ".join([seg["text"] for seg in transcript])

    prompt = f"""
    Summarize this content clearly in simple language:

    {full_text}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role":"user","content":prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content
