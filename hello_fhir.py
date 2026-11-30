import requests
import streamlit as st

BASE = "https://r4.smarthealthit.org"

st.title("FHIR Patient Summary")
st.caption("Synthetic patient data from a public FHIR R4 test server")

r = requests.get(
    f"{BASE}/Patient",
    params={"_count": 5},
    headers={"Accept": "application/fhir+json"},
)
r.raise_for_status()
bundle = r.json()

rows = []
for entry in bundle.get("entry", []):
    p = entry["resource"]
    name = p.get("name", [{}])[0]
    rows.append({
        "ID": p["id"],
        "Name": " ".join(name.get("given", [])) + " " + name.get("family", ""),
        "Gender": p.get("gender", ""),
        "Birth date": p.get("birthDate", ""),
    })

st.table(rows)