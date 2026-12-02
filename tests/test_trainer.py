import pytest
import train


def test_metriques_v1_suffisantes(models):
    _, _, info = models
    assert info["classification"]["metrics"]["accuracy"] >= 0.95
    assert info["regression"]["metrics"]["r2"] >= 0.98


def test_info_complete(models):
    _, _, info = models
    assert info["version"] == "v1" and info["algo"] == "linear"
    assert len(info["classification"]["features"]) == 30
    assert "mean area" not in info["regression"]["features"]
    assert set(info["examples"]) == {"malin", "benin"}


def test_algo_inconnu():
    with pytest.raises(ValueError):
        train.build_models("xgboost")
