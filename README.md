# bc-mlops · Stack ML « Breast Cancer »

[![CI](https://github.com/fssm-ameksa/bc-mlops/actions/workflows/ci.yml/badge.svg)](https://github.com/fssm-ameksa/bc-mlops/actions/workflows/ci.yml)

Projet fil rouge du module *Cloud Computing et Déploiement IA* (Université Mundiapolis) :
un Job entraîne deux modèles (classification malin/bénin, régression de `mean area`),
MinIO les stocke, une API FastAPI les sert, Redis compte les prédictions et Streamlit les affiche.

| Dossier | Contenu |
| --- | --- |
| `app/api`, `app/front`, `app/trainer` | code et Dockerfile des 3 images |
| `k8s/` | manifestes Kubernetes du TP 5 (`01-secrets.yaml` n'est jamais versionné) |
| `tests/` | tests pytest de l'API et de l'entraînement |
| `.github/workflows/ci.yml` | pipeline : lint → tests → build et push sur GHCR |

## En local

```powershell
py -3.11 -m venv .venv ; .\.venv\Scripts\Activate.ps1
pip install -r app/api/requirements.txt -r app/trainer/requirements.txt -r requirements-dev.txt
ruff check .
pytest
```

## Images publiées

`ghcr.io/fssm-ameksa/bc-api`, `bc-front`, `bc-trainer` : tags `main`, `sha-…` et `x.y.z` (tag Git `vx.y.z`).
