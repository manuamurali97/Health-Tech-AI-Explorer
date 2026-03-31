from fastapi import APIRouter

from ... import ai_service, datasets
from ...models import (
    Dataset,
    Domain,
    GenerateAISolutionRequest,
    GenerateAISolutionResponse,
)

router = APIRouter(tags=["healthtech-ai-explorer"])


@router.get("/domains", response_model=list[Domain])
async def get_domains() -> list[Domain]:
    return datasets.get_domains()


@router.get("/datasets/{domain}", response_model=list[Dataset])
async def get_datasets(domain: str) -> list[Dataset]:
    return datasets.get_datasets_for_domain(domain)


@router.post(
    "/generate_ai_solution",
    response_model=GenerateAISolutionResponse,
)
async def generate_ai_solution(
    payload: GenerateAISolutionRequest,
) -> GenerateAISolutionResponse:
    return ai_service.generate_ai_solution(payload)

