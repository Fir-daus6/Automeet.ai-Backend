# app/services/notes_service.py

from sqlalchemy.orm import Session
from app.models.meeting_notes import MeetingNotes
from app.models.meeting_transcripts import MeetingTranscript


class NotesService:

    def generate_summary(self, transcript_text: str) -> str:
        """
        Simple placeholder summary logic (you can later replace with LLM)
        """
        return transcript_text[:300] + "..." if len(transcript_text) > 300 else transcript_text

    def extract_action_items(self, transcript_text: str) -> str:
        """
        Placeholder logic for action items
        Later you can plug in GPT / Claude / local LLM
        """
        return "Action items extraction not implemented yet"

    def create_notes(
        self,
        db: Session,
        meeting_id: int,
        transcript_text: str
    ) -> MeetingNotes:

        summary = self.generate_summary(transcript_text)
        action_items = self.extract_action_items(transcript_text)

        notes = MeetingNotes(
            meeting_id=meeting_id,
            summary=summary,
            action_items=action_items
        )

        db.add(notes)
        db.commit()
        db.refresh(notes)

        return notes