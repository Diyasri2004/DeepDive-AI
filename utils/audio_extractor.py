import ffmpeg

def extract_audio(video_path, output_path="audio.wav"):
    try:
        (
            ffmpeg
            .input(video_path)
            .output(output_path, format='wav')
            .run(overwrite_output=True)
        )
        return output_path
    except Exception as e:
        print("Error extracting audio:", e)
        return None
