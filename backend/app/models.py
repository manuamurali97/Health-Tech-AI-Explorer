from typing import List, Dict, Optional

from pydantic import BaseModel


class Domain(BaseModel):
    id: str
    name: str
    description: Optional[str] = None


class Dataset(BaseModel):
    id: str
    name: str
    description: str
    domain: str
    source: str
    url: Optional[str] = None


class GenerateAISolutionRequest(BaseModel):
    domain: str
    problem: str
    model: Optional[str] = "fast"

class FeasibilityAssessment(BaseModel):
    score: int
    data_availability: str
    technical_complexity: str
    deployment_difficulty: str
    estimated_effort: str

class ArchitectureNode(BaseModel):
    id: str
    label: str
    type: str
    description: Optional[str] = None


class ArchitectureEdge(BaseModel):
    from_node: str
    to_node: str


class AIArchitecture(BaseModel):
    title: str
    description: Optional[str] = None
    nodes: List[ArchitectureNode]
    edges: List[ArchitectureEdge]


class GenerateAISolutionResponse(BaseModel):
    domain: str
    problem: str
    ai_approaches: List[str]
    datasets: List[str]
    challenges: List[str]

    research_papers: List[Dict] = []
    implementation_plan: List[str] = []
    feasibility: Optional[FeasibilityAssessment] = None

    ai_architecture: Optional[AIArchitecture] = None
    raw_output: Optional[str] = None

