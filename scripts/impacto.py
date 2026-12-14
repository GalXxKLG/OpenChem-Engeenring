"""Report public repository activity. No telemetry or personal-data collection."""
import json
import os
from datetime import datetime, timedelta, timezone
from urllib.request import Request, urlopen

REPO="GalXxKLG/OpenChem-Engeenring"

def get(path):
    headers={"Accept":"application/vnd.github+json","User-Agent":"OpenChem-impact-report"}
    token=os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"]="Bearer "+token
    with urlopen(Request("https://api.github.com"+path,headers=headers),timeout=30) as r:
        return json.load(r),r.headers.get("Link","")

def informe():
    repo,_=get("/repos/"+REPO)
    ahora=datetime.now(timezone.utc)
    corte=ahora-timedelta(days=365)
    externos=set()
    total=0
    pagina=1
    while True:
        prs,links=get(f"/repos/{REPO}/pulls?state=closed&per_page=100&page={pagina}")
        for pr in prs:
            fecha=pr.get("merged_at")
            if not fecha or datetime.fromisoformat(fecha.replace("Z","+00:00"))<corte:
                continue
            total+=1
            user=pr.get("user") or {}
            login=user.get("login","")
            if login and login.casefold()!=repo["owner"]["login"].casefold() and user.get("type")!="Bot" and not login.endswith("[bot]"):
                externos.add(login.casefold())
        if 'rel="next"' not in links:
            break
        pagina+=1
    return {"fecha_utc":ahora.isoformat(),"fuente":"GitHub REST API","repositorio":REPO,
            "estrellas":repo["stargazers_count"],"forks":repo["forks_count"],
            "pr_fusionadas_365_dias":total,"autores_externos_unicos_365_dias":len(externos),
            "nota":"Cuentas de GitHub, no personas verificadas. No incluye visitas web ni descargas."}

if __name__=="__main__":
    print(json.dumps(informe(),ensure_ascii=False,indent=2))
