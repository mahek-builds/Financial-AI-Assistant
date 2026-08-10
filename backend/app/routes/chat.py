from fastapi import APIRouter
from fastapi.responses import PlainTextResponse, StreamingResponse

from app.models import ChatRequest
from app.services.cohere_services import stream_chat

router = APIRouter()


@router.post("/chat", response_class=PlainTextResponse)
def chat(request: ChatRequest) -> StreamingResponse:
    return StreamingResponse(
        stream_chat(request.message),
        media_type="text/plain",
    )
