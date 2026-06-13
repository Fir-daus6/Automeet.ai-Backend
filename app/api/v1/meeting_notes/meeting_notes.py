from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.database import get_async_session
from app.models.meeting_notes import MeetingNotes
from app.crud.meeting_notes import meeting_note_crud

from app.schemas.meeting_notes import (
    MeetingNotesCreateSchema,
    MeetingNotesUpdateSchema,
    MeetingNotesResponseSchema,
    MeetingNotesListResponseSchema,
    MeetingNotesFilters,
)

from app.utils.responses import (
    success_response,
    not_found_response,
    bad_request_response,
)


class MeetingNotesRouter:
    def __init__(self):
        self.router = APIRouter()
        self.crud = meeting_note_crud
        self.router.add_api_route(
            "/",
            self.create_notes,
            methods=["POST"],
            status_code=status.HTTP_201_CREATED,
            response_model=MeetingNotesResponseSchema,
        )

        self.router.add_api_route(
            "/",
            self.get_notes,
            methods=["GET"],
            response_model=MeetingNotesListResponseSchema,
        )

        self.router.add_api_route(
            "/{note_id}",
            self.get_note,
            methods=["GET"],
            response_model=MeetingNotesResponseSchema,
        )

        self.router.add_api_route(
            "/{note_id}",
            self.update_note,
            methods=["PUT"],
            response_model=MeetingNotesResponseSchema,
        )

        self.router.add_api_route(
            "/{note_id}",
            self.delete_note,
            methods=["DELETE"],
            response_model=MeetingNotesResponseSchema,
        )

    
    async def create_notes(
        self,
        data: MeetingNotesCreateSchema,
        db: AsyncSession = Depends(get_async_session),
    ):
        note = await self.crud.create(db=db, obj_in=data)

        return success_response(
            "Meeting notes created successfully",
            data=note,
        )

    
    async def get_notes(
        self,
        filters: MeetingNotesFilters = Depends(),
        db: AsyncSession = Depends(get_async_session),
    ):
        query_filters = []

        if filters.meeting_id:
            query_filters.append(MeetingNotes.meeting_id == filters.meeting_id)

        if filters.search:
            query_filters.append(
                (MeetingNotes.summary.ilike(f"%{filters.search}%"))
                | (MeetingNotes.action_items.ilike(f"%{filters.search}%"))
            )

        notes = await self.crud.get_multi(
            db=db,
            query_filters=query_filters,
            **filters.model_dump(exclude_none=True),
        )

        return success_response(
            "Meeting notes fetched successfully",
            data=notes,
        )

    async def get_note(
        self,
        note_id: str,
        db: AsyncSession = Depends(get_async_session),
    ):
        note = await self.crud.get(db=db, uuid=note_id)

        if not note:
            return not_found_response("Meeting note not found")

        return success_response(
            "Meeting note fetched successfully",
            data=note,
        )

    
    async def update_note(
        self,
        note_id: str,
        data: MeetingNotesUpdateSchema,
        db: AsyncSession = Depends(get_async_session),
    ):
        note = await self.crud.get(db=db, uuid=note_id)

        if not note:
            return not_found_response("Meeting note not found")

        updated = await self.crud.update(
            db=db,
            db_obj=note,
            obj_in=data,
        )

        return success_response(
            "Meeting note updated successfully",
            data=updated,
        )

    
    async def delete_note(
        self,
        note_id: str,
        db: AsyncSession = Depends(get_async_session),
    ):
        note = await self.crud.get(db=db, uuid=note_id)

        if not note:
            return not_found_response("Meeting note not found")

        await self.crud.remove(db=db, db_obj=note)

        return success_response(
            "Meeting note deleted successfully",
            data=None,
        )