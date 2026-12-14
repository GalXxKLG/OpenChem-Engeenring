from scripts import impacto

def test_externos(monkeypatch):
    from datetime import datetime, timezone
    fecha=datetime.now(timezone.utc).isoformat()
    prs=[{"merged_at":fecha,"user":{"login":"Owner","type":"User"}},
         {"merged_at":fecha,"user":{"login":"Alumna","type":"User"}},
         {"merged_at":fecha,"user":{"login":"alumna","type":"User"}},
         {"merged_at":fecha,"user":{"login":"bot[bot]","type":"Bot"}},
         {"merged_at":None,"user":{"login":"Otro","type":"User"}}]
    def fake(path):
        if "/pulls?" in path:
            return prs,""
        return {"owner":{"login":"Owner"},"stargazers_count":2,"forks_count":1},""
    monkeypatch.setattr(impacto,"get",fake)
    r=impacto.informe()
    assert r["autores_externos_unicos_365_dias"]==1
    assert r["pr_fusionadas_365_dias"]==4
