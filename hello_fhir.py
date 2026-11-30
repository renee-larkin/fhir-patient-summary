import requests

BASE = "https://r4.smarthealthit.org"

r = requests.get(
    f"{BASE}/Patient",
    params={"_count": 5},
    headers={"Accept": "application/fhir+json"},
)
r.raise_for_status()
bundle = r.json()

for entry in bundle.get("entry", []):
    p = entry["resource"]
    name = p.get("name", [{}])[0]
    given = " ".join(name.get("given", []))
    print(p["id"], given, name.get("family", ""))