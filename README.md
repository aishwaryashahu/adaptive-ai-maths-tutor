# Adaptive AI Maths Tutor

An explainable and adaptive maths learning application built with Python and Streamlit.

## Project objective

The project aims to help learners practise mathematics through structured questions, reliable Python-based calculations, personalised hints and clear explanations.

This repository is being developed as a production-style GenAI data science portfolio project.

## Current status

Day 1 establishes the initial project foundation.

The current application contains:

- A minimal Streamlit user interface
- A corporate-style Python folder structure
- Dependency management through `requirements.txt`
- Git exclusions for generated files and secrets
- Initial project documentation

AI, LangGraph, databases and deployment are intentionally outside the Day 1 scope.

## Technology stack

- Python
- Streamlit
- GitHub
- GitHub Codespaces
- GitHub Actions planned
- LangGraph planned
- Streamlit Community Cloud planned

## Project structure

```text
adaptive-ai-maths-tutor/
├── .github/
│   └── workflows/
├── docs/
├── src/
│   └── adaptive_ai_maths_tutor/
├── tests/
├── .gitignore
├── app.py
├── README.md
└── requirements.txt
```

## Run locally in GitHub Codespaces

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

## Security

Secrets and API keys must never be committed to this repository.

Local environment files and Streamlit secrets are excluded through `.gitignore`.

## Development workflow

Work is completed using feature branches and reviewed through pull requests before being merged into `main`.

The Day 1 foundation work is tracked in GitHub Issue #1.