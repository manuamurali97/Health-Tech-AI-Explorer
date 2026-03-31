from typing import List, Optional

from pydantic import BaseModel


class HealthcareDomain(BaseModel):
    id: str
    name: str
    description: Optional[str] = None


class Dataset(BaseModel):
    id: str
    name: str
    description: str
    source: str
    domain_id: str
    url: Optional[str] = None


class IdeaRequest(BaseModel):
    domain_id: str
    domain_name: str
    problem_statement: str
    dataset_ids: Optional[List[str]] = None


class AISolutionIdea(BaseModel):
    title: str
    description: str
    modalities: List[str]


class IdeaResponse(BaseModel):
    ideas: List[AISolutionIdea]

