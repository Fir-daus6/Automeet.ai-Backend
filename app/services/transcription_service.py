from faster_whisper import WhisperModel
from typing import Optional, List, Tuple


class TranscriptionService:

    def __init__(self, model_size: str = "base"):
        """
        Load Whisper model once when service starts
        """
        self.model = WhisperModel(model_size, compute_type="int8")

    def transcribe_audio(self, audio_path: str) -> str:
        """
        Transcribe full audio file into text
        """
        segments, info = self.model.transcribe(audio_path)

        transcript = " ".join(segment.text for segment in segments)

        return transcript

    def transcribe_with_segments(
        self, audio_path: str
    ) -> Tuple[str, List[dict]]:
        """
        Returns both full text + timestamped segments
        Useful for meeting apps (very important for your project)
        """

        segments, info = self.model.transcribe(audio_path)

        full_text = []
        segment_data = []

        for segment in segments:
            full_text.append(segment.text)

            segment_data.append({
                "start": segment.start,
                "end": segment.end,
                "text": segment.text
            })

        return " ".join(full_text), segment_data