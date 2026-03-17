from utils.audio_extractor import extract_audio
from services.transcriber import transcribe_audio

class Pipeline:

    def __init__(self, filepath):
        self.filepath = filepath
        self.audio_path = None
        self.transcript = None

    def run(self):
        self.audio_path = extract_audio(self.filepath)
        self.transcript = transcribe_audio(self.audio_path)
        return self.transcript
