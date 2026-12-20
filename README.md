<div align="center">

# AI TrustLens

**Review an AI-generated answer before you act on it.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0.3-20232A?logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite)
![CS50](https://img.shields.io/badge/CS50-Final%20Project-9E1B32)

[Try the live demo](https://sahithya-ai-trustlens.onrender.com/) · [Quick start](#quick-start) · [How it works](#how-it-works) · [Project structure](#project-structure)

</div>

![AI TrustLens showing a risk score and the signals triggered by a sample answer](docs/demo.webp)

## Try this first: two low-risk answers, one wrong

TrustLens scores two near-identical answers **0**, even though one contradicts the reference. [Run the three-case evaluation example](examples/README.md) to see what the wording score can and cannot tell you. No API key or real user data is needed.

## Overview

AI TrustLens is a Flask web app that reviews AI-generated text. Paste an answer to see a numerical risk score, risk level, and feedback on where the answer may need stronger evidence or further verification. I built it for my CS50 final project. The hosted demo runs the same analyzer without saving submissions or exposing analysis history.

| Feature | What you can do |
| --- | --- |
| **Review an answer** | Check for uncertainty, strong claims, missing citations, and language associated with sensitive topics. |
| **Read the feedback** | See which signals were flagged and where independent verification may help. |
| **Revisit past results** | Browse analyses saved to the local SQLite database. |

## Try the workflow

Open [Answer Diff](https://sahithya-ai-trustlens.onrender.com/compare) to compare the original and revised answers in two panels. The score change reflects text-based signals. Submissions are processed without storing the answers.

1. Open the live demo and use the prefilled sample answer.
2. Select **Analyze answer** to see a risk score and the signals that contributed to it.
3. Try a second answer with clearer sourcing and compare the feedback.

## Quick start

```bash
git clone https://github.com/sahithya9550/ai-trustlens.git
cd ai-trustlens
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app init-db
python -m flask --app app run
```

On Windows PowerShell, activate the environment with `.\.venv\Scripts\Activate.ps1`.

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). Paste an answer into the analyzer and submit it. No API key is required.

> [!IMPORTANT]
> Run `init-db` only when setting up a fresh database. It deletes previous analysis history.

![Answer Diff comparing the risk signals of two sample answers](docs/answer-diff.webp)

## How it works

```mermaid
flowchart TD
    A["Paste an AI-generated answer"] --> B["Flask applies text rules"]
    B --> C["Show score, risk, and feedback"]
    B --> D["Save analysis to SQLite"]
    D --> E["Browse analysis history"]
```

The analyzer uses local text rules, so its results depend on the wording of the answer. The score summarizes those signals and cannot establish factual accuracy. For consequential decisions, check the original sources. The local app saves submitted text to its history database.

## Project structure

| Path | Purpose |
| --- | --- |
| [app.py](app.py) | Routes, text analysis, database initialization, and history |
| [schema.sql](schema.sql) | SQLite table definition |
| [templates/](templates/) | Analyzer, result, and history pages |
| [static/](static/) | Styles and client-side behavior |
| [requirements.txt](requirements.txt) | Python dependencies |

## Acknowledgments

This project uses AI assistance for planning and drafting portions of the code and documentation. The final design decisions, testing, project customization, and submission responsibility remain my own. This disclosure is included to follow CS50's final project academic honesty guidance.
