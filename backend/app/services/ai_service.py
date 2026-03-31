from typing import List

from ..models.schemas import AISolutionIdea, IdeaRequest


def generate_ai_ideas(payload: IdeaRequest) -> List[AISolutionIdea]:
    """
    Placeholder implementation for AI idea generation.
    Replace with a real LLM call (e.g. OpenAI) as needed.
    """
    base_context = f"{payload.domain_name} / {payload.problem_statement}".strip()

    ideas: list[AISolutionIdea] = [
        AISolutionIdea(
            title="Risk stratification assistant",
            description=(
                "Use a predictive model to stratify patients into risk tiers based on "
                "EHR, claims, and wearable data, surfacing high-risk cases to clinicians."
            ),
            modalities=["tabular EHR", "time-series vitals"],
        ),
        AISolutionIdea(
            title="Workflow-aware triage recommender",
            description=(
                "Combine NLP over clinical notes with workflow data to recommend next "
                "best actions (labs, imaging, referrals) while explaining the rationale."
            ),
            modalities=["NLP on notes"],
        ),
        AISolutionIdea(
            title="Population health insights dashboard",
            description=(
                "Cluster similar patients and surface cohort-level trends to inform "
                "screening programs and targeted interventions."
            ),
            modalities=["unsupervised learning", "visual analytics"],
        ),
    ]

    if base_context:
        for idea in ideas:
            idea.description += f" Tailored for: {base_context}."

    return ideas

