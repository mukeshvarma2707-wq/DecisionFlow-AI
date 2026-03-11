from backend.transcription import transcribe_audio
from backend.extractor import extract_meeting_info


def process_input(audio_file=None, transcript_text=None):

    transcript = ""

    # Case 1: audio input
    if audio_file is not None:

        # save uploaded file temporarily
        audio_path = "uploads/temp_audio.wav"

        with open(audio_path, "wb") as f:
            f.write(audio_file.read())

        transcript = transcribe_audio(audio_path)

    # Case 2: text input
    elif transcript_text:
        transcript = transcript_text

    else:
        return "", {}

    # Extract meeting insights using LLM
    result = extract_meeting_info(transcript)

    return transcript, result