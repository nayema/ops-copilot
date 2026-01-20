import logging
import uuid
from fastapi import FastAPI
from api.schemas import ChatRequest, ChatResponse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    trace_id = str(uuid.uuid4())
    
    logger.info(f"trace_id={trace_id} user_message_length={len(request.user_message)}")
    
    return ChatResponse(
        reply="stubbed response",
        trace_id=trace_id,
        model="stub-model-v0"
    )
