"""Generate deterministic synthetic data for Resume Matcher AI.

Run from the repository root:
    python -m src.matcher.data_gen
"""
from __future__ import annotations

import argparse
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

SKILLS = [
    "Python", "python ", "Java", "JavaScript", "Node.js", "NodeJS",
    "SQL", "PostgreSQL", "Excel", "Power BI", "Machine Learning",
    "scikit-learn", "FastAPI", "Django", "React", "HTML", "CSS",
    "Git", "Docker", "AWS", "Linux", "Communication", "Project Management",
    "Data Analysis", "Statistics", "C++", "C#", "TypeScript",
]
CITIES = [
    "Lilongwe", "Blantyre", "Mzuzu", "Zomba", "Nairobi", "Lusaka",
    "Kampala", "Johannesburg", "Cape Town", "Remote",
]
TITLES = [
    "Junior Python Developer", "Data Analyst", "Machine Learning Intern",
    "Backend Engineer", "Frontend Developer", "Software Engineer",
    "Business Intelligence Analyst", "Graduate Software Developer",
    "Data Science Associate", "API Developer",
]


def _write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, sort_keys=True, ensure_ascii=False, separators=(",", ":")))
            handle.write("\n")


def generate(output_dir: str | Path = "data/synthetic", seed: int = 42) -> dict[str, int]:
    """Write 300 candidates, 60 jobs, and 1,200 outcomes using a local seeded RNG."""
    rng = random.Random(seed)
    output = Path(output_dir)

    candidates: list[dict[str, Any]] = []
    for index in range(1, 301):
        skills = rng.sample(SKILLS, k=rng.randint(3, 8))
        years = rng.choices(
            population=[0, 1, 2, 3, 4, 5, 6, 7, 8, 10],
            weights=[18, 18, 16, 13, 10, 8, 6, 4, 3, 1],
            k=1,
        )[0]
        name = f"Candidate {index:03d}"
        resume = (
            f"{name} is based in {rng.choice(CITIES)} with {years} years of experience. "
            f"Skills include {', '.join(skills)}. "
            f"Interested in practical software and data projects."
        )
        candidates.append({
            "candidate_id": f"C{index:04d}",
            "city": rng.choice(CITIES),
            "years_exp": years,
            "raw_skills": skills,
            "resume_text": resume,
        })

    jobs: list[dict[str, Any]] = []
    base = datetime(2025, 1, 1, tzinfo=timezone.utc)
    for index in range(1, 61):
        required = rng.sample(SKILLS, k=rng.randint(2, 5))
        preferred_pool = [skill for skill in SKILLS if skill not in required]
        preferred = rng.sample(preferred_pool, k=min(len(preferred_pool), rng.randint(1, 3)))
        created = base + timedelta(days=rng.randint(0, 180), minutes=rng.randint(0, 1439))
        jobs.append({
            "job_id": f"J{index:04d}",
            "title": rng.choice(TITLES),
            "required_skills": required,
            "preferred_skills": preferred,
            "created_at": created.isoformat().replace("+00:00", "Z"),
        })

    outcomes: list[dict[str, Any]] = []
    for _ in range(1200):
        candidate = rng.choice(candidates)
        job = rng.choice(jobs)
        applied = base + timedelta(days=rng.randint(0, 180), minutes=rng.randint(0, 1439))
        candidate_skill_set = {s.strip().lower() for s in candidate["raw_skills"]}
        required_skill_set = {s.strip().lower() for s in job["required_skills"]}
        overlap = len(candidate_skill_set & required_skill_set) / max(1, len(required_skill_set))
        experience_factor = min(candidate["years_exp"] / 5, 1.0)
        probability = min(0.95, 0.12 + 0.68 * overlap + 0.15 * experience_factor)
        outcomes.append({
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": applied.isoformat().replace("+00:00", "Z"),
            "shortlisted": int(rng.random() < probability),
        })

    _write_jsonl(output / "candidates.jsonl", candidates)
    _write_jsonl(output / "jobs.jsonl", jobs)
    _write_jsonl(output / "application_outcomes.jsonl", outcomes)
    return {"candidates": len(candidates), "jobs": len(jobs), "application_outcomes": len(outcomes)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="data/synthetic")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    counts = generate(args.output_dir, args.seed)
    print(json.dumps(counts, sort_keys=True))


if __name__ == "__main__":
    main()
