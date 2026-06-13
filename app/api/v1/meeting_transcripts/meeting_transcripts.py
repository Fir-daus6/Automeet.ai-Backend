from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.database import get_async_session
from app.models.meeting_transcripts import MeetingTranscript
from app.crud.meeting_transcripts import meeting_transcript_crud

from app.schemas.meeting_transcripts import (
    MeetingTranscriptCreateSchema,
    MeetingTranscriptUpdateSchema,
    MeetingTranscriptResponseSchema,
    MeetingTranscriptListResponseSchema,
    MeetingTranscriptFilters,
)

from app.utils.responses import (
    success_response,
    not_found_response,
    bad_request_response,
)


class MeetingTranscriptRouter:
    def __init__(self):
        self.router = APIRouter()
        self.crud = meeting_transcript_crud

        # CREATE
        self.router.add_api_route(
            "/",
            self.create_transcript,
            methods=["POST"],
            status_code=status.HTTP_201_CREATED,
            response_model=MeetingTranscriptResponseSchema,
        )

        # LIST
        self.router.add_api_route(
            "/",
            self.get_transcripts,
            methods=["GET"],
            response_model=MeetingTranscriptListResponseSchema,
        )

        # GET ONE
        self.router.add_api_route(
            "/{transcript_id}",
            self.get_transcript,
            methods=["GET"],
            response_model=MeetingTranscriptResponseSchema,
        )

        # UPDATE
        self.router.add_api_route(
            "/{transcript_id}",
            self.update_transcript,
            methods=["PUT"],
            response_model=MeetingTranscriptResponseSchema,
        )

        # DELETE
        self.router.add_api_route(
            "/{transcript_id}",
            self.delete_transcript,
            methods=["DELETE"],
            response_model=MeetingTranscriptResponseSchema,
        )

    
    async def create_transcript(
        self,
        data: MeetingTranscriptCreateSchema,
        db: AsyncSession = Depends(get_async_session),
    ):
        # optional validation (meeting must exist)
        transcript = await self.crud.create(db=db, obj_in=data)

        return success_response(
            "Transcript created successfully",
            data=transcript,
        )

    
    async def get_transcripts(
        self,
        filters: MeetingTranscriptFilters = Depends(),
        db: AsyncSession = Depends(get_async_session),
    ):
        query_filters = []

        if filters.meeting_id:
            query_filters.append(MeetingTranscript.meeting_id == filters.meeting_id)

        if filters.language:
            query_filters.append(MeetingTranscript.language == filters.language)

        if filters.search:
            query_filters.append(
                MeetingTranscript.transcript_text.ilike(f"%{filters.search}%")
            )

        transcripts = await self.crud.get_multi(
            db=db,
            query_filters=query_filters,
            **filters.model_dump(exclude_none=True),
        )

        return success_response(
            "Transcripts fetched successfully",
            data=transcripts,
        )

    
    async def get_transcript(
        self,
        transcript_id: str,
        db: AsyncSession = Depends(get_async_session),
    ):
        transcript = await self.crud.get(db=db, uuid=transcript_id)

        if not transcript:
            return not_found_response("Transcript not found")

        return success_response(
            "Transcript fetched successfully",
            data=transcript,
        )


    async def update_transcript(
        self,
        transcript_id: str,
        data: MeetingTranscriptUpdateSchema,
        db: AsyncSession = Depends(get_async_session),
    ):
        transcript = await self.crud.get(db=db, uuid=transcript_id)

        if not transcript:
            return not_found_response("Transcript not found")

        updated = await self.crud.update(
            db=db,
            db_obj=transcript,
            obj_in=data,
        )

        return success_response(
            "Transcript updated successfully",
            data=updated,
        )

    
    async def delete_transcript(
        self,
        transcript_id: str,
        db: AsyncSession = Depends(get_async_session),
    ):
        transcript = await self.crud.get(db=db, uuid=transcript_id)

        if not transcript:
            return not_found_response("Transcript not found")

        await self.crud.remove(db=db, db_obj=transcript)

        return success_response(
            "Transcript deleted successfully",
            data=None,
        )