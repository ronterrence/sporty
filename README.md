# Sporty

A tiny Python CLI that prints age-based nutrition guidance for sporty kids.

## What’s in here

- `sporty_kids_v1.py` — CLI entrypoint
- `guidance.py` — immutable guidance model
- `repository.py` — JSON loading logic
- `service.py` — age validation and guidance selection
- `renderers.py` — terminal formatting
- `nutrition.json` — single source of truth for nutrition guidance
- `tests/` — unit tests
- `.env` — local environment file placeholder

## Requirements

- Python 3.9+

## Run it

### 🌐 Web App (Recommended)

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Opens in your browser at `http://localhost:8501`

### 📱 CLI (Legacy)

Interactive mode:

```bash
python sporty_kids_v1.py
```

Direct age lookup:

```bash
python sporty_kids_v1.py --age 8
python sporty_kids_v1.py --age 11
python sporty_kids_v1.py --age 15
```

## Run tests

```bash
python -m unittest discover -s tests
```

## Behavior

- Ages `5–9` map to **Under 10** guidance
- Ages `10–12` map to **Pre-teens** guidance
- Ages `13–19` map to **Teenagers** guidance
- Ages under `5` return a warning to consult a pediatrician

## Design notes

This version was refactored to be more DRY and testable:

- `nutrition.json` is now the only source of guidance content
- the CLI orchestrates instead of hardcoding data
- age selection is rule-based using `min_age` and `max_age`
- rendering is separated from business logic

In pattern-ish terms, the project now uses:

- a **Value Object** style model via `Guidance`
- a lightweight **Repository** for loading JSON data
- a small **Service Layer** for age validation and group selection
- a renderer function that keeps presentation concerns separate

## Environment

This project does not currently require environment variables, but a `.env` file has been added as a local placeholder for future config.

## Deployment

The Streamlit web app can be deployed to **Streamlit Cloud** with zero infrastructure costs.

See [`STREAMLIT_DEPLOYMENT.md`](./STREAMLIT_DEPLOYMENT.md) for step-by-step deployment instructions.
