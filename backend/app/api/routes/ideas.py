from fastapi import APIRouter

from ...models.schemas import IdeaRequest, IdeaResponse
from ...services.ai_service import generate_ai_ideas

router = APIRouter(prefix="/ideas", tags=["ideas"])


@router.post("/", response_model=IdeaResponse)
async def create_ideas(payload: IdeaRequest) -> IdeaResponse:
    ideas = generate_ai_ideas(payload)
    return IdeaResponse(ideas=ideas)

