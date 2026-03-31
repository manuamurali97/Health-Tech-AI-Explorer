import json
import os
from typing import Any, Dict, List, Tuple

import requests
import re

from .models import GenerateAISolutionRequest, GenerateAISolutionResponse

from .datasets import get_datasets_for_domain

from .llm_service import call_fast_model, call_quality_model, call_mistral_model

from .research_service import search_arxiv_papers

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")


PROMPT_TEMPLATE = """You are an expert in healthcare AI.

Domain: {domain}

Problem:
{problem}

Available datasets in this domain:
{datasets}

Relevant research papers:
{papers}

Suggest:
1. possible AI approaches
2. relevant datasets
3. potential technical challenges
4. a short implementation plan (4 to 5 steps)
5. feasibility assessment of the project

You must include the feasibility object.

The response must be a single valid JSON object.
Return ONLY valid JSON.

Do NOT include explanations or markdown.

The JSON must follow EXACTLY this structure:

{{
  "ai_approaches": [" bullet point"],
  "datasets": [" bullet point"],
  "challenges": [" bullet point"],
  "implementation_plan": [" bullet point"],
  "feasibility": {{
    "score": integer from 1 to 10,
    "data_availability": "low | medium | high",
    "technical_complexity": "low | medium | high",
    "deployment_difficulty": "low | medium | high",
    "estimated_effort": "short description"
  }},
   "ai_architecture": {{
    "title": "short title of the AI system",
    "description": "short description",

    "nodes": [
      {{
        "id": "n1",
        "label": "step name",
        "type": "data_source | processing | feature_engineering | model | evaluation | output | application",
        "description": "short explanation"
      }}
    ],

    "edges": [
      {{
        "from_node": "n1",
        "to_node": "n2"
      }}
    ]
  }}
}}

"""

def _build_prompt(domain: str, problem: str, papers=None) -> str:
    datasets = get_datasets_for_domain(domain)

    dataset_lines = [
        f"- {d.name}: {d.description}"
        for d in datasets
    ]

    dataset_context = "\n".join(dataset_lines) if dataset_lines else "No datasets available."

    paper_context = ""

    if papers:
        paper_lines = [
            f"- {p['title']} ({p['year']})"
            for p in papers
        ]
        paper_context = "\n".join(paper_lines)
    else:
        paper_context = "No research papers found."

    return PROMPT_TEMPLATE.format(
        domain=domain,
        problem=problem,
        datasets=dataset_context,
        papers = paper_context
    )


# def _call_ollama(prompt: str) -> str:
#     """
#     Call a local Ollama server and return the raw response text.
#     """
#     url = f"{OLLAMA_BASE_URL.rstrip('/')}/api/generate"

#     payload = {
#         "model": OLLAMA_MODEL,
#         "prompt": prompt,
#         "stream": False
#     }

#     response = requests.post(url, json=payload, timeout=300)
#     response.raise_for_status()

#     data = response.json()

#     return data.get("response", "").strip()

def _parse_structured_output(raw: str):
    ai_approaches = []
    datasets = []
    challenges = []
    implementation_plan = []
    feasibility = None
    ai_architecture = None

    if not raw:
        return (
            ["- Model returned empty output."],
            ["- No dataset suggestions."],
            ["- Model produced no output."],
            ["- No implementation plan generated."]
        )

    try:
        cleaned = raw.replace("```json", "").replace("```", "").strip()
        

        # locate JSON block
        start = cleaned.find("{")
        end = cleaned.rfind("}")

        if start == -1:
            raise ValueError("No JSON start")

        if end == -1:
            # JSON was cut off → try to repair
            cleaned = cleaned[start:]

            # attempt to auto-close JSON structures
            open_braces = cleaned.count("{")
            close_braces = cleaned.count("}")

            open_brackets = cleaned.count("[")
            close_brackets = cleaned.count("]")

            cleaned += "]" * (open_brackets - close_brackets)
            cleaned += "}" * (open_braces - close_braces)
        else:
            cleaned = cleaned[start:end+1]

        obj = json.loads(cleaned)

        ai_approaches = obj.get("ai_approaches", [])
        datasets = obj.get("datasets", [])
        challenges = obj.get("challenges", [])
        implementation_plan = obj.get("implementation_plan",[])
        feasibility = obj.get("feasibility")
        ai_architecture = obj.get("ai_architecture")

        if feasibility is None:
            feasibility = {
                "score": 6,
                "data_availability": "medium",
                "technical_complexity": "medium",
                "deployment_difficulty": "medium",
                "estimated_effort": "Prototype possible in 3-6 months"
            }

    except Exception as e:
        print("JSON PARSE ERROR:", e)
        print("RAW MODEL OUTPUT:", raw)

        lines = raw.split("\n")

        def clean_line(line):
            line = line.strip().strip('",').strip()
            return line

        bullet_lines = []

        for l in lines:
            l = l.strip()

            # keep only real bullet items
            if l.startswith('"') or l.startswith("-"):
                cleaned = clean_line(l)

                # remove JSON structure lines
                if (
                    "ai_approaches" in cleaned
                    or "datasets" in cleaned
                    or "challenges" in cleaned
                    or "[" in cleaned
                ):
                    continue

                bullet_lines.append(cleaned)

        # distribute bullets
        for line in bullet_lines:
            lower = line.lower()

            if any(k in lower for k in ["cnn", "network", "learning", "model", "transformer", "ensemble", "attention"]):
                ai_approaches.append(line)

            elif any(k in lower for k in ["dataset", "chexpert", "mimic", "rsna", "tcga", "lidc", "isic", "ham"]):
                datasets.append(line)

            elif any(k in lower for k in ["challenge", "imbalance", "variability", "privacy", "regulatory", "noise"]):
                challenges.append(line)

            elif any(k in lower for k in ["collect", "preprocess", "train", "evaluate", "deploy", "validation", "pipeline"]):
                implementation_plan.append(line)

        if not ai_approaches:
            ai_approaches = ["- No structured approaches parsed from model output."]
        if not datasets:
            datasets = ["- No structured datasets parsed from model output."]
        if not challenges:
            challenges = ["- No structured challenges parsed from model output."]
        if not implementation_plan:
            implementation_plan = ["1. Collect and preprocess medical datasets",
        "2. Train an AI model suitable for the task",
        "3. Evaluate the model using clinical metrics",
        "4. Deploy the model in a clinical workflow"]

    return ai_approaches, datasets, challenges, implementation_plan,feasibility, ai_architecture

def generate_ai_solution(payload: GenerateAISolutionRequest) -> GenerateAISolutionResponse:
    """
    Generate AI solution ideas using a local Ollama model and return structured bullet-point lists.
    """
    #prompt = _build_prompt(domain=payload.domain, problem=payload.problem)
    #raw_output = _call_ollama(prompt)

    research_papers = search_arxiv_papers(payload.problem)

    prompt = _build_prompt(
        domain=payload.domain,
        problem=payload.problem,
        papers=research_papers
    )

    print("\n===== RETRIEVED PAPERS =====")
    print(research_papers)

    print("\n===== PROMPT SENT TO MODEL =====")
    print(prompt)

    if payload.model == "quality":
        raw_output = call_quality_model(prompt)

    elif payload.model == "mistral":
        raw_output = call_mistral_model(prompt)

    else:
        raw_output = call_fast_model(prompt)

    ai_approaches, datasets, challenges, implementation_plan, feasibility, ai_architecture = _parse_structured_output(raw_output)

    return GenerateAISolutionResponse(
        domain=payload.domain,
        problem=payload.problem,
        ai_approaches=ai_approaches,
        datasets=datasets,
        challenges=challenges,
        research_papers=research_papers,
        implementation_plan=implementation_plan,
        feasibility= feasibility,
        ai_architecture= ai_architecture,
        raw_output=raw_output,
        
    )

