# NeuroSymbolic AI

[![CI](https://github.com/karthikrshet/NeuroSymbolic-AI/actions/workflows/ci.yml/badge.svg)](https://github.com/karthikrshet/NeuroSymbolic-AI/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

An experiment: a fraud model and eight written rules look at the same payment. What changes when a rule may overrule the model?

**All payments are made up** by [`generator.py`](ml/datasets/generator.py), which also decides with a formula and some chance which ones are fraud. The results say something about this method, and nothing about real fraud.

## Result

1,000 payments that the model has not seen:

| | Model alone | Model and rules |
| --- | ---: | ---: |
| Accuracy | 81.6% | 81.5% |
| Precision | 67.1% | **73.0%** |
| Recall | **44.5%** | 35.3% |
| F1 | **0.535** | 0.476 |
| A hard rule was followed, all payments | 99.7% | **100%** |
| Sent to a person | | 203 |

- **The combination raises fewer false alarms and misses more fraud.** On the whole, it is not the better detector here.
- **What the rules give is a guarantee.** A payment to a sanctioned country is always refused, whatever the model thinks. A hard rule applied to 16 of the 1,000 payments, and the model alone would have let 3 of those through.
- 203 payments go to a person, and count as "not fraud" in this table. With good reviewers, the recall would be higher.
- The probabilities are calibrated on the training rows, which makes them too sure of themselves (expected calibration error 0.10). Rows of their own would be the right way.

```bash
python -m experiments.evaluator
```

## How it works

```mermaid
flowchart LR
    P[Payment] --> M[Random forest] --> F{Decision}
    P --> R[8 rules] --> F
    F -->|a hard rule fired| X[Reject]
    F -->|both agree| A[Approve or reject]
    F -->|unsure, or they disagree| H[A person decides]
```

- [Rules](knowledge_base/rules/financial_risk_rules.json) are data, with a priority and a mark for the ones that always win.
- Every decision is saved with the rules that fired, the features that mattered most (SHAP) and the hash of the entry before it.
- The five "agents" in the code are five steps in a fixed order.
- The chat turns a sentence into the fields of a payment, and can use a language model for it if you give it a key.

## Start

You need Python 3.11 or 3.12, and Node.js 18 or newer for the website.

```bash
git clone https://github.com/karthikrshet/NeuroSymbolic-AI && cd NeuroSymbolic-AI
pip install -r requirements.txt
uvicorn backend.app.main:app --port 8000        # http://127.0.0.1:8000/docs

cd frontend && npm install && npm run dev       # http://localhost:3000
```

`python -m pytest` runs the 27 tests.

**Not for production.** The endpoints for decisions, rules and training do not ask for a login.

The saved model only opens with the version of scikit-learn that made it, so `requirements.txt` pins it. `python -m ml.training.trainer` trains it again.

[MIT](LICENSE)
