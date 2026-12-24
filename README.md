# NationShield: a Case Study in Bias

A screening prototype whose own code shows why nationality must not decide risk.

<!-- demo:start -->
[![Watch the demo of NationShield: a Case Study in Bias](./demo-thumbnail.jpg)](https://drive.google.com/file/d/1EGXYJDE38hRvxOGyWUzI1fH-xSGHMDti/view)

**[Watch the video on Google Drive](https://drive.google.com/file/d/1EGXYJDE38hRvxOGyWUzI1fH-xSGHMDti/view)** (3:09, AI voice) · [Architecture](./ARCHITECTURE.md) · [Narration script](./DEMO_SCRIPT.md)

**Status:** Walkthrough - not suitable for real use
<!-- demo:end -->

## The problem

Automated screening can look objective while it repeats prejudice. Testing the rules makes that visible.

## What it does

- Identity check against a mock database
- Rule-based risk score
- Watchlist page
- Bias check of the rules

## How it works

```mermaid
flowchart LR
    n00["Streamlit app<br/>src/app.py"]
    n10["ID check<br/>Mock database"]
    n11["Face and voice<br/>Random without models"]
    n20["Risk score<br/>Fixed rules"]
    n30["Dashboard<br/>Sample numbers"]
    n00 --> n10
    n00 --> n11
    n10 --> n20
    n11 --> n20
    n20 --> n30
```

## Components

| Part | Where | What it does |
|---|---|---|
| App | `src/app.py` | Streamlit pages |
| Risk rules | `src/threat/scoring.py` | Score and levels |
| Face guess | `src/screening/face_nationality.py` | Random fallback |
| ID check | `src/auth/aadhaar.py` | Mock lookup |
| Mock data | `src/data/init_db.py` | Generated people |

## Design decisions

- Kept as a case study
- The bias check can be repeated with the code shown

## Run it

```
pip install -r requirements.txt
streamlit run src/app.py
```

## Built with

Python, Streamlit, SQLite, OpenCV

## Known limits

- Must not be used on people
- Nationality guesses are random, and nationality scores are invented
- Dashboard numbers are fixed sample values
