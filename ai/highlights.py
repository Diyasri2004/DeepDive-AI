from openai import OpenAI
import os

def generate_highlights(transcript):

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    formatted = "\n".join(
        [f"{seg['timestamp']} sec - {seg['text']}" for seg in transcript]
    )

    prompt = f"""
    From this transcript, identify the most important and impactful moments.

    Rules:
    - Choose only the most valuable segments
    - Ignore filler speech
    - Prefer definitions, key insights, conclusions, important explanations
    - Output 5–10 highlights max
    - Format exactly:

    🔥 Highlights

    00:45 — Important concept explained
    02:10 — Key definition
    05:20 — Major insight

    Transcript:
    {formatted}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role":"user","content":prompt}],
        temperature=0.2
    )

    return response.choices[0].message.content
