# Resume Matcher AI

A reproducible AI-powered resume matching system that uses synthetic candidate profiles, job postings, skill normalization, and hybrid ranking algorithms to evaluate candidate-job compatibility with fairness and safety considerations.

> **Project status:** Week 1 repository bootstrap. Skill taxonomy, ranking, fairness controls, and API expansion are planned for subsequent phases.

## Week 1 scope

The synthetic data generator creates:

| Dataset | Records | Fields |
|---|---:|---|
| Candidates | 300 | `candidate_id`, `city`, `years_exp`, `raw_skills`, `resume_text` |
| Job postings | 60 | `job_id`, `title`, `required_skills`, `preferred_skills`, `created_at` |
| Application outcomes | 1,200 | `candidate_id`, `job_id`, `applied_at`, `shortlisted` |

Timestamps cover a six-month window from 1 January through 30 June 2025. Raw skills deliberately include inconsistent casing, whitespace, and aliases (for example, `Python` / `python ` and `Node.js` / `NodeJS`) to support the later taxonomy work. Some profiles have zero or limited experience to represent early-career candidates.

## Repository layout

```text
resume-marcher-ai/
├── src/matcher/
│   ├── __init__.py
│   ├── data_gen.py
│   ├── taxonomy/       # Week 2: skill normalization
│   ├── ranking/        # Week 3: hybrid matching
│   ├── safety/         # Week 4: fairness and safeguards
│   └── api/            # Week 3: FastAPI routes
├── tests/
│   └── test_data_gen.py
├── data/synthetic/     # Generated JSONL files (not committed)
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```

2. Install pinned dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Generate the synthetic datasets:

   ```bash
   python -m src.matcher.data_gen
   ```

   The generator writes `candidates.jsonl`, `jobs.jsonl`, and `application_outcomes.jsonl` to `data/synthetic/`. It uses seed `42` by default. To choose another seed or output directory:

   ```bash
   python -m src.matcher.data_gen --seed 42 --output-dir data/synthetic
   ```

## Tests

Run from the repository root:

```bash
python -m pytest -q
```

The tests verify the required record counts, output files, six-month timestamp window, and byte-identical output across two runs with the same seed.

## API scaffold

Start the development API with:

```bash
uvicorn src.matcher.api.main:app --reload
```

Health check: `GET /health`.

## Responsible-use note

The data is entirely synthetic and is intended for engineering and evaluation exercises. Synthetic shortlist labels are illustrative, not evidence of actual hiring outcomes. Do not use protected characteristics or proxy variables to make real employment decisions. Any future matching system should be evaluated for validity, bias, explainability, privacy, and meaningful human oversight.

## Roadmap

- **Week 1:** Reproducible repository bootstrap and seeded synthetic data.
- **Week 2:** Skill taxonomy and normalization.
- **Week 3:** Hybrid matcher, evaluation, and FastAPI routes.
- **Week 4:** Fairness evaluation, input safety, and prompt guardrails.
