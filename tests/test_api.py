def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_info(client):
    r = client.get("/api/info")
    assert r.status_code == 200
    body = r.json()
    assert body["model_version"] == "v1"
    assert body["algo"] == "linear"


def test_cle_api_obligatoire(client, models):
    _, _, info = models
    r = client.post("/api/predict/classification", json={"features": info["examples"]["malin"]})
    assert r.status_code == 401


def test_classification_malin(client, headers, models):
    _, _, info = models
    r = client.post("/api/predict/classification", headers=headers, json={"features": info["examples"]["malin"]})
    assert r.status_code == 200
    assert r.json()["prediction"] == "malin"


def test_classification_benin(client, headers, models):
    _, _, info = models
    r = client.post("/api/predict/classification", headers=headers, json={"features": info["examples"]["benin"]})
    assert r.status_code == 200
    assert r.json()["prediction"] == "benin"


def test_seuil_lu_dans_le_configmap(client):
    main_config = client.get("/api/info").json()["model_config"]
    assert main_config["threshold_malin"] == 0.5


def test_regression_mean_area(client, headers, models):
    _, _, info = models
    exemple = dict(info["examples"]["malin"])
    vraie_surface = exemple.pop("mean area")
    r = client.post("/api/predict/regression", headers=headers, json={"features": exemple})
    assert r.status_code == 200
    assert abs(r.json()["prediction"] - vraie_surface) / vraie_surface < 0.15


def test_mesure_inconnue(client, headers):
    r = client.post("/api/predict/classification", headers=headers, json={"features": {"taille": 3.0}})
    assert r.status_code == 422


def test_stats_redis(client, redis_up):
    r = client.get("/api/stats")
    assert r.status_code == 200
    assert "classification" in r.json()
