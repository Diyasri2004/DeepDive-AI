from openai import OpenAI
import os

def ask_question(transcript, question):

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    content = " ".join([seg["text"] for seg in transcript])

    prompt = f"""
    Answer the question using ONLY the information from the content below.

    If answer is not present, say:
    "This was not mentioned in the content."

    Content:
    {content}

    Question:
    {question}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role":"user","content":prompt}],
        temperature=0.2
    )

    return response.choices[0].message.content
