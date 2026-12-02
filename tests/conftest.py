"""Prépare l'API pour les tests : modèles entraînés en mémoire, sans MinIO."""

import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "app" / "api"))
sys.path.insert(0, str(ROOT / "app" / "trainer"))

# Variables lues par main.py au moment de l'import : on les fixe AVANT d'importer.
CONFIG = ROOT / "tests" / "model-config.test.yaml"
os.environ.setdefault("REDIS_HOST", "localhost")  # service Redis de la CI
os.environ["API_KEY"] = "test-key"
os.environ["MODEL_CONFIG_PATH"] = str(CONFIG)

import main  # noqa: E402  (app/api/main.py)
import train  # noqa: E402  (app/trainer/train.py)


@pytest.fixture(scope="session")
def models():
    """Entraîne une fois les modèles v1 (linear), comme le Job bc-train-v1."""
    return train.train("linear", "v1")


@pytest.fixture()
def client(models):
    from fastapi.testclient import TestClient

    clf, reg, info = models
    CONFIG.write_text("threshold_malin: 0.5\n", encoding="utf-8")
    main.state.update(classifier=clf, regressor=reg, info=info, error=None, health_broken=False)
    return TestClient(main.app)  # sans « with » : le thread de chargement MinIO ne démarre pas


@pytest.fixture()
def headers():
    return {"X-API-Key": "test-key"}


@pytest.fixture()
def redis_up():
    if not main.redis_ok():
        pytest.skip("Redis absent (en local) : test exécuté dans la CI")
