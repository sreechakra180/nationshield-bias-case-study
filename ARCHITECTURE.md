# Architecture: NationShield: a Case Study in Bias

## Overview

Automated screening can look objective while it repeats prejudice. Testing the rules makes that visible. A screening prototype whose own code shows why nationality must not decide risk.

## Diagram

```mermaid
flowchart LR
  n0["Streamlit app<br/><small>src/app.py</small>"]
  n1["ID check<br/><small>Mock database</small>"]
  n2["Face and voice<br/><small>Random without models</small>"]
  n3["Risk score<br/><small>Fixed rules</small>"]
  n4["Dashboard<br/><small>Sample numbers</small>"]
  n0 --> n1
  n0 --> n2
  n1 --> n3
  n2 --> n3
  n3 --> n4
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| App | `src/app.py` | Streamlit pages |
| Risk rules | `src/threat/scoring.py` | Score and levels |
| Face guess | `src/screening/face_nationality.py` | Random fallback |
| ID check | `src/auth/aadhaar.py` | Mock lookup |
| Mock data | `src/data/init_db.py` | Generated people |

## Data flow

1. Enter an identity number
2. Look it up in the mock database
3. Guess nationality from face and voice (random here)
4. Add up fixed scores
5. Show a risk level

## Key design decisions

- Kept as a case study
- The bias check can be repeated with the code shown

## Limitations and current status

**Status:** Walkthrough - not suitable for real use

- Must not be used on people
- Nationality guesses are random, and nationality scores are invented
- Dashboard numbers are fixed sample values
- The same photo gets a different, random nationality each time
- The risk of each nationality is a table that was typed in, not measured
- The README describes a different project (MudletQ)
