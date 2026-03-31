export interface Domain {
  id: string;
  name: string;
  description?: string | null;
}

export interface Dataset {
  id: string;
  name: string;
  description: string;
  domain: string;
  source: string;
  url?: string | null;
}

export interface GenerateAISolutionRequest {
  domain: string;
  problem: string;
  model?: "fast" | "quality";
}

export interface ResearchPaper {
  title: string;
  url: string;
  year: string;
}

export interface GenerateAISolutionResponse {
  domain: string;
  problem: string;
  model?: string;

  ai_approaches: string[];
  datasets: string[];
  challenges: string[];

  research_papers?: ResearchPaper[];
  implementation_plan?: string[];
  feasibility?: Feasibility;

  ai_architecture?: {
    title: string;
    description?: string;
    nodes: {
      id: string;
      label: string;
      type: string;
      description?: string;
    }[];
    edges: {
      from_node: string;
      to_node: string;
    }[];
  };

  raw_output?: string;
}

const API_BASE_URL =
  (import.meta.env.VITE_API_BASE_URL as string | undefined) ??
  "http://localhost:8000/api";

export async function fetchDomains(): Promise<Domain[]> {
  const res = await fetch(`${API_BASE_URL}/domains`);
  if (!res.ok) {
    throw new Error(`Failed to load domains: ${res.statusText}`);
  }
  return res.json();
}

export async function fetchDatasets(domainId: string): Promise<Dataset[]> {
  const res = await fetch(`${API_BASE_URL}/datasets/${encodeURIComponent(domainId)}`);
  if (!res.ok) {
    throw new Error(`Failed to load datasets: ${res.statusText}`);
  }
  return res.json();
}

export async function generateAISolution(
  payload: GenerateAISolutionRequest,
): Promise<GenerateAISolutionResponse> {
  const res = await fetch(`${API_BASE_URL}/generate_ai_solution`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(payload),
  });

  if (!res.ok) {
    throw new Error(`Failed to generate AI solution: ${res.statusText}`);
  }

  return res.json();
}

export interface Feasibility {
  score: number
  data_availability: string
  technical_complexity: string
  deployment_difficulty: string
  estimated_effort: string
}

