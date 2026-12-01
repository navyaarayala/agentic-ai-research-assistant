# Agentic AI Research Assistant

[![Python CI](https://github.com/navyaarayala/agentic-ai-research-assistant/actions/workflows/ci.yml/badge.svg)](https://github.com/navyaarayala/agentic-ai-research-assistant/actions)
![Python](https://img.shields.io/badge/Python-3.14-blue)
![LangGraph](https://img.shields.io/badge/Framework-LangGraph-green)
![Gemini](https://img.shields.io/badge/LLM-Google%20Gemini-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Overview

An agentic AI research assistant designed to automate
multi-step research, evidence retrieval, evaluation,
adaptive query refinement, and structured report generation.

The application uses LangGraph to orchestrate specialized
agents and supports optional Google Gemini integration
with retry mechanisms and rule-based fallback.

## Key Features

- Multi-agent research orchestration
- LLM-powered research planning
- Wikipedia evidence retrieval
- Evidence relevance scoring
- Adaptive search query refinement
- Feedback-driven research iterations
- Retrieval-augmented report generation
- Numbered citation validation
- Automatic retries and exponential backoff
- Model fallback and graceful degradation
- Automated testing with GitHub Actions
- Secure environment-based API configuration

## System Architecture

```mermaid
flowchart TD
    A[User Research Question] --> B[Planner Agent]
    B --> C[Research Agent]
    C --> D[Wikipedia Search Tool]
    D --> C
    C --> E[Evaluator Agent]
    E --> F{Sufficient Evidence or Iteration Limit?}
    F -->|No| G[Adaptive Query Refinement]
    G --> C
    F -->|Yes| H[Writer Agent]
    H --> I[Research Report with Citations]

    J[Gemini LLM Client] -.-> B
    J -.-> G
    J -.-> H
    K[Retry and Model Fallback] -.-> J
```

## Agent Responsibilities

| Agent | Responsibility |
|---|---|
| Planner | Generates focused research queries |
| Researcher | Retrieves and deduplicates evidence |
| Evaluator | Scores relevance and assesses sufficiency |
| Writer | Synthesizes findings into a cited report |

## Technology Stack

- Python
- LangGraph
- Google Gemini API
- Pydantic
- Wikipedia API
- Pytest
- GitHub Actions
- GitHub Codespaces

## Project Structure

```text
agentic-ai-research-assistant/
├── .github/
│   └── workflows/
│       └── ci.yml
├── src/
│   ├── agents/
│   │   ├── planner.py
│   │   ├── researcher.py
│   │   ├── evaluator.py
│   │   └── writer.py
│   ├── tools/
│   │   └── search.py
│   ├── llm_client.py
│   ├── state.py
│   ├── workflow.py
│   └── main.py
├── tests/
├── docs/
├── examples/
├── requirements.txt
├── LICENSE
└── README.md
```

## Installation

```bash
git clone https://github.com/navyaarayala/agentic-ai-research-assistant.git

cd agentic-ai-research-assistant

python -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt
```

## Running the Application

### Rule-Based Mode

No Gemini API key is required. Internet access is
required for Wikipedia retrieval.

```bash
USE_LLM=false python -m src.main "What is machine learning?" --max-iterations 2
```

### LLM-Powered Mode

Configure GEMINI_API_KEY securely using an environment
variable or GitHub Codespaces secret.

Optionally configure GEMINI_MODEL to select a supported
Gemini model.

```bash
USE_LLM=true python -m src.main "How does retrieval-augmented generation work?" --max-iterations 2
```

The generated Markdown report is saved to:

```text
results/research_report.md
```

## Report Structure

Each research report contains:

- Research question
- Key findings
- Numbered source citations
- Evidence assessment
- References
- Insufficient-evidence warnings when applicable

## Testing

```bash
USE_LLM=false python -m pytest -v
```

The test suite covers:

- Shared state validation
- Research planning
- Evidence retrieval
- Evidence evaluation
- Report generation
- LangGraph workflow integration
- LLM retry and fallback behavior
- Adaptive query refinement
- Citation validation

LLM unit tests use mocked responses and do not
require API credentials.

GitHub Actions automatically runs the test suite
on pushes and pull requests to the main branch.

## Reliability and Security

- API keys are stored outside source code.
- Retryable API errors trigger exponential backoff.
- Alternative models are attempted when retries fail.
- Rule-based agents remain available during LLM outages.
- Research iterations are bounded.
- Retrieved evidence is deduplicated by URL.
- Generated citation numbers are checked against
  retrieved sources.

## Current Limitations

- Research retrieval is currently limited to Wikipedia.
- Evidence scoring uses lexical relevance heuristics.
- Citation validation does not guarantee factual accuracy.
- Query refinement checks the most recent query set,
  rather than the entire search history.
- Live Gemini generation remains unverified due to
  HTTP 503 responses during initial integration testing.
- LLM integration behavior is covered by mocked tests.

## Future Enhancements

- Semantic relevance scoring using embeddings
- Additional academic and web search providers
- Claim-level factual consistency evaluation
- Streamlit research dashboard
- Persistent research history
- LLM observability and performance monitoring

## Author

**Navya Rayala**

GitHub: https://github.com/navyaarayala

## License

This project is licensed under the MIT License.
