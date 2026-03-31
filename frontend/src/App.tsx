import React, { useEffect, useState } from "react";
import {
  Domain,
  Dataset,
  fetchDomains,
  fetchDatasets,
  generateAISolution,
  GenerateAISolutionResponse,
} from "./api";

import headerImg from "../assets/headerImg2.png";

import AIDiagram from "./components/AIArchitectureDiagram";

const App: React.FC = () => {
  const [domains, setDomains] = useState<Domain[]>([]);
  const [selectedDomain, setSelectedDomain] = useState<string>("");
  const [datasets, setDatasets] = useState<Dataset[]>([]);
  const [problem, setProblem] = useState<string>("");
  const [solution, setSolution] = useState<GenerateAISolutionResponse | null>(null);
  const [loadingDomains, setLoadingDomains] = useState(false);
  const [loadingDatasets, setLoadingDatasets] = useState(false);
  const [loadingSolution, setLoadingSolution] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [model, setModel] = useState<"fast" | "quality" | "mistral">("mistral");
  const [problemSuggestions, setProblemSuggestions] = useState<string[]>([]);

  useEffect(() => {
    const loadDomains = async () => {
      try {
        setLoadingDomains(true);
        const data = await fetchDomains();
        setDomains(data);
        if (data.length > 0) {
          setSelectedDomain(data[0].id);
        }
      } catch (err) {
        setError((err as Error).message);
      } finally {
        setLoadingDomains(false);
      }
    };

    loadDomains();
  }, []);

useEffect(() => {
  const loadDatasets = async () => {
    if (!selectedDomain) {
      setDatasets([]);
      setProblemSuggestions([]);
      return;
    }

    try {
      setLoadingDatasets(true);

      // existing dataset fetch
      const data = await fetchDatasets(selectedDomain);
      setDatasets(data);

      // NEW: fetch suggested problems
      const res = await fetch(
        `http://localhost:8000/api/problem_suggestions/${selectedDomain}`
      );
      const suggestions = await res.json();
      setProblemSuggestions(suggestions);

    } catch (err) {
      setError((err as Error).message);
    } finally {
      setLoadingDatasets(false);
    }
  };

  loadDatasets();
}, [selectedDomain]);

  const handleGenerate = async () => {
    if (!selectedDomain || !problem.trim()) {
      setError("Please select a domain and describe a healthcare problem.");
      return;
    }
    try {
      setError(null);
      setLoadingSolution(true);
      setSolution(null);
      const data = await generateAISolution({
        domain: selectedDomain,
        problem: problem.trim(),
        model: model,
      });
      setSolution(data);
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setLoadingSolution(false);
    }
  };

  return (
    <div className="app">
      <div className="ai-background"></div>
      <header
        className="app-header"
        style={{
          backgroundImage: `url(${headerImg})`,
          backgroundSize: "cover",
          backgroundPosition: "center 60%",
          filter: "brightness(1.15) contrast(1.1)"
        }}
      > 
      <h1>Health Tech AI Explorer</h1>  
      <p>Explore healthcare AI domains, datasets, and solution ideas</p> 
      </header>

      <main className="app-main">
        <section className="panel">
          <h2>1. Select a Domain</h2>
          {loadingDomains ? (
            <p className="muted">Loading domains...</p>
          ) : (
            <select
              value={selectedDomain}
              onChange={(e) => setSelectedDomain(e.target.value)}
              className="select"
            >
              {domains.map((d) => (
                <option key={d.id} value={d.id}>
                  {d.name}
                </option>
              ))}
            </select>
          )}
          {selectedDomain && (
            <p className="muted">
              {domains.find((d) => d.id === selectedDomain)?.description}
            </p>
          )}
        </section>

        <section className="panel">
          <h2>2. Datasets in this Domain</h2>
          {loadingDatasets ? (
            <p className="muted">Loading datasets...</p>
          ) : datasets.length === 0 ? (
            <p className="muted">No datasets found for this domain.</p>
          ) : (
            <ul className="dataset-list">
              {datasets.map((ds) => (
                <li key={ds.id} className="dataset-item">
                  <div className="dataset-title">{ds.name}</div>
                  <div className="dataset-meta">
                    <span>{ds.source}</span>
                    {ds.url && (
                      <a href={ds.url} target="_blank" rel="noreferrer">
                        View dataset
                      </a>
                    )}
                  </div>
                  <p className="dataset-description">{ds.description}</p>
                </li>
              ))}
            </ul>
          )}
        </section>

        <section className="panel">
          <h2>3. Describe a Healthcare Problem</h2>
          <div style={{ marginBottom: "0.5rem" }}>
            <label className="muted">Model</label>
            <select
              className="select"
              value={model}
              onChange={(e) => setModel(e.target.value as "fast" | "quality" | "mistral")}
            >
              <option value="mistral">Mistral Cloud (recommended)</option>
              <option value="fast">Fast model (phi3)</option>
              <option value="quality">Quality model (llama3)</option>
              
            </select>
          </div>
          {problemSuggestions.length > 0 && (
            <div className="problem-suggestions">
              <p className="muted">Suggested problems:</p>

              <div className="suggestion-list">
                {problemSuggestions.map((s, i) => (
                  <button
                    key={i}
                    className="suggestion-chip"
                    onClick={() => setProblem(s)}
                  >
                    {s}
                  </button>
                ))}
              </div>
            </div>
          )}
          <textarea
            className="textarea"
            placeholder="e.g. Reduce 30-day readmissions for heart failure patients..."
            rows={4}
            value={problem}
            onChange={(e) => setProblem(e.target.value)}
          />
          <button
            className="button"
            onClick={handleGenerate}
            disabled={loadingSolution || !selectedDomain}
          >
            {loadingSolution ? "Generating..." : "Generate AI Solution"}
          </button>
          {error && <p className="error">{error}</p>}
        </section>

        <section className="panel">
          <h2>4. AI Suggestions</h2>
          {!solution && !loadingSolution && (
            <p className="muted">
              Describe a problem and click &ldquo;Generate AI Solution&rdquo; to see ideas.
            </p>
          )}

          {solution && (
         <div className="solution-grid animate-insights">
          <div className="insight-card">
            <h3>Possible AI approaches</h3>
            <ul>
              {solution.ai_approaches.map((item, idx) => (
                <li key={idx}>{item}</li>
              ))}
            </ul>
          </div>

          <div className="insight-card">
            <h3>Relevant datasets</h3>
            <ul>
              {solution.datasets.map((item, idx) => (
                <li key={idx}>{item}</li>
              ))}
            </ul>
          </div>

          <div className="insight-card">
            <h3>Potential technical challenges</h3>
            <ul>
              {solution.challenges.map((item, idx) => (
                <li key={idx}>{item}</li>
              ))}
            </ul>
          </div>

          {solution?.implementation_plan && solution.implementation_plan.length > 0 && (
            <div className="insight-card">
              <h3>Implementation Plan</h3>
              <ol>
                {solution.implementation_plan.map((step, idx) => (
                  <li key={idx}>{step}</li>
                ))}
              </ol>
            </div>
          )}

          {solution?.research_papers && solution.research_papers.length > 0 && (
            <div className="insight-card">
              <h3>Research Papers</h3>
              <ul>
                {solution.research_papers.map((paper, idx) => (
                  <li key={idx}>
                    <strong>{paper.title}</strong> ({paper.year}){" "}
                    <a href={paper.url} target="_blank" rel="noreferrer">
                      Open Paper →
                    </a>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {solution?.feasibility && (
          <div className="insight-card">
            <h3>Feasibility Assessment</h3>

            <p><strong>Score:</strong> {solution.feasibility.score}/10</p>

            <p><strong>Data availability:</strong> {solution.feasibility.data_availability}</p>

            <p><strong>Technical complexity:</strong> {solution.feasibility.technical_complexity}</p>

            <p><strong>Deployment difficulty:</strong> {solution.feasibility.deployment_difficulty}</p>

            <p><strong>Estimated effort:</strong> {solution.feasibility.estimated_effort}</p>
          </div>
        )}
 
        {solution?.ai_architecture && (
          <div className="insight-card" style={{ gridColumn: "1 / -1" }}>
            <h3>AI System Architecture</h3>

            {solution.ai_architecture.description && (
              <p className="muted">{solution.ai_architecture.description}</p>
            )}

            <AIDiagram architecture={solution.ai_architecture} />
          </div>
        )}

        </div>
          )}

        {solution?.raw_output && (
          <details style={{ marginTop: "1rem" }}>
            <summary>Model raw output</summary>
            <pre style={{ whiteSpace: "pre-wrap", fontSize: "0.8rem" }}>
              {solution.raw_output}
            </pre>
          </details>
        )} 
        </section>
      </main>

      <footer className="app-footer">
        <span>Powered by FastAPI, React, local LLM (Ollama) and Mistral Cloud.</span>
      </footer>
    </div>
  );
};

export default App;

