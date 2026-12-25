# AI Engineering Journey

A structured, hands-on journey toward becoming a professional AI Engineer by building practical, reliable, and production-oriented AI applications.

## Career Objective

Develop industry-ready AI Engineering skills with a focus on:

- Large Language Models (LLMs)
- Generative AI
- Retrieval-Augmented Generation (RAG)
- AI Agents and Multi-Agent Systems
- Model Context Protocol (MCP)
- AI Automation
- Backend Engineering and APIs
- Production Deployment and Monitoring

## Technology Stack

**Core Development**
- Python 3.12
- Git and GitHub
- VS Code
- Virtual Environments

**Generative AI**
- Google Gemini API
- Google Gen AI SDK
- LangChain
- LangGraph
- Pydantic

**Backend and Deployment**
- FastAPI
- REST APIs
- Docker
- PostgreSQL

**Engineering Practices**
- Prompt Engineering
- Structured Outputs
- API Integration
- Error Handling and Retries
- Token Usage and Cost Awareness
- Latency Measurement
- Testing and Evaluation
- Security and Observability

## Repository Structure

```text
AI-Engineering-Journey/
├── week-01/
│   └── day-01/
│       ├── .venv/
│       ├── config.py
│       ├── first_llm_call.py
│       └── hello.py
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

Note: Actual environment files and virtual environments are excluded from Git tracking.

## Learning Roadmap

| Weeks | Learning Area | Portfolio Project |
|---|---|---|
| 01–02 | Python for AI Engineers | AI Study Buddy |
| 03–04 | Generative AI and LangChain | AI CV Analyzer |
| 05–06 | Retrieval-Augmented Generation | UniGuide |
| 07–08 | AI Agents, LangSmith and MCP | AI Research Agent |
| 09–10 | LangGraph and Multi-Agent Systems | Job Hunt Copilot |
| 11–12 | AI Automation with n8n | AI Business Assistant |
| 13 | Capstone and Production Deployment | FYP-Level AI Product |

## Current Progress

### Week 01 — Day 01
**Introduction to AI Engineering and First LLM Integration**

Completed learning activities:

- Python environment setup
- Virtual environment configuration
- Git repository initialization
- GitHub integration
- Gemini API key configuration
- Environment variable management
- First successful LLM API requests
- Temperature experimentation
- Token usage analysis
- Response latency measurement
- API error codes and retry configuration
- Pydantic fundamentals
- Configuration refactoring
- Dependency management

## Getting Started

### Prerequisites

- Python 3.12+
- Git
- VS Code
- Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/farhan-ml/ai-engineering-journey.git
cd ai-engineering-journey
```

### 2. Create a virtual environment

```powershell
python -m venv week-01/day-01/.venv
```

### 3. Activate the environment

```powershell
.\week-01\day-01\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Never commit actual API keys or secrets to GitHub.

### 6. Run the first LLM application

```powershell
python week-01/day-01/first_llm_call.py
```

## Engineering Principles

1. Write clean, readable, maintainable code.
2. Understand concepts instead of blindly copying code.
3. Build practical solutions to real-world problems.
4. Handle errors and edge cases.
5. Protect credentials and sensitive information.
6. Measure performance and resource consumption.
7. Evaluate AI outputs instead of blindly trusting them.
8. Document architecture and implementation decisions.
9. Build, deploy, and continuously improve projects.

## Portfolio Goals

- Six practical AI portfolio projects.
- One production-oriented capstone project.
- Documented GitHub repositories.
- Deployed application demonstrations.
- Technical documentation and architecture diagrams.
- Demonstrable AI Engineering skills.

## Author

**AI Engineering Learning Portfolio**

GitHub: https://github.com/farhan-ml

---

*Learning by building. Engineering with purpose. Improving through continuous practice.*