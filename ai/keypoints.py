from openai import OpenAI
import os

def generate_keypoints(transcript):

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    full_text = " ".join([seg["text"] for seg in transcript])

    prompt = f"""
    Extract the most important key insights from this content.

    Rules:
    - Only bullet points
    - Clear and short
    - No long sentences
    - Focus on important concepts

    Content:
    {full_text}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role":"user","content":prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content
