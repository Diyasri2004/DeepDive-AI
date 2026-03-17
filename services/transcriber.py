import whisper

def transcribe_audio(audio_path):
    model = whisper.load_model("base")  # use small model for now
    result = model.transcribe(audio_path)

    transcript = []
    for segment in result["segments"]:
        transcript.append({
            "timestamp": round(segment["start"], 2),
            "text": segment["text"]
        })

    return transcript
