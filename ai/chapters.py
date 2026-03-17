from openai import OpenAI
import os

def generate_chapters(transcript):

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    formatted_text = "\n".join(
        [f"{seg['timestamp']} sec - {seg['text']}" for seg in transcript]
    )

    prompt = f"""
    Divide this transcript into logical chapters based on topic changes.

    Rules:
    - Create meaningful chapter titles
    - Include timestamp where chapter starts
    - Detect topic shifts intelligently
    - Output format:

    00:00 - Chapter Title
    02:15 - Next Topic
    05:40 - Another Section

    Transcript:
    {formatted_text}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role":"user","content":prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content
