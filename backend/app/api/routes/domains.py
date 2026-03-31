from fastapi import APIRouter

from ...models.schemas import Dataset, HealthcareDomain
from ...services.dataset_service import list_domains, list_datasets_by_domain

router = APIRouter(prefix="/domains", tags=["domains"])


@router.get("/", response_model=list[HealthcareDomain])
async def get_domains() -> list[HealthcareDomain]:
    return list_domains()


@router.get("/{domain_id}/datasets", response_model=list[Dataset])
async def get_datasets_for_domain(domain_id: str) -> list[Dataset]:
    return list_datasets_by_domain(domain_id)

