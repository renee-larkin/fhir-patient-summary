import requests
import streamlit as st

BASE = "https://r4.smarthealthit.org"
HEADERS = {"Accept": "application/fhir+json"}


def fhir_search(resource, params):
    """Search the FHIR server and return a list of resources."""
    r = requests.get(f"{BASE}/{resource}", params=params, headers=HEADERS)
    r.raise_for_status()
    return [e["resource"] for e in r.json().get("entry", [])]


def code_text(concept):
    """Get readable text from a FHIR CodeableConcept."""
    if not concept:
        return ""
    if concept.get("text"):
        return concept["text"]
    codings = concept.get("coding") or []
    if codings:
        return codings[0].get("display") or codings[0].get("code", "")
    return ""


st.title("FHIR Patient Summary")
st.caption("Synthetic patient data from a public FHIR R4 test server")

# --- Patient list ---
rows = []
for p in fhir_search("Patient", {"_count": 20}):
    names = p.get("name") or []
    if not names:
        continue
    name = names[0]
    if not name.get("given") and not name.get("family"):
        continue
    rows.append({
        "ID": p["id"],
        "Name": " ".join(name.get("given", [])) + " " + name.get("family", ""),
        "Gender": p.get("gender", ""),
        "Birth date": p.get("birthDate", ""),
    })

st.table(rows)

if not rows:
    st.stop()

# --- Patient detail ---
choice = st.selectbox("Choose a patient", rows, format_func=lambda r: r["Name"])
pid = choice["ID"]
st.header(choice["Name"])

# Medications
st.subheader("Medications")
med_rows = []
for m in fhir_search("MedicationRequest", {"patient": pid, "_count": 50}):
    med = code_text(m.get("medicationCodeableConcept"))
    if not med:
        med = m.get("medicationReference", {}).get("display", "")
    med_rows.append({
        "Medication": med,
        "Status": m.get("status", ""),
        "Date": m.get("authoredOn", "")[:10],
    })
if med_rows:
    st.table(med_rows)
else:
    st.write("No medications on file.")

# Allergies
st.subheader("Allergies")
allergy_rows = []
for a in fhir_search("AllergyIntolerance", {"patient": pid}):
    allergy_rows.append({
        "Allergy": code_text(a.get("code")),
        "Status": code_text(a.get("clinicalStatus")),
        "Criticality": a.get("criticality", ""),
    })
if allergy_rows:
    st.table(allergy_rows)
else:
    st.write("No allergies on file.")

# Labs
st.subheader("Recent labs")
lab_rows = []
for o in fhir_search("Observation", {"patient": pid, "category": "laboratory",
                                     "_sort": "-date", "_count": 20}):
    if "valueQuantity" in o:
        q = o["valueQuantity"]
        value = f'{q.get("value", "")} {q.get("unit", "")}'
    elif "valueString" in o:
        value = o["valueString"]
    else:
        value = code_text(o.get("valueCodeableConcept"))
    lab_rows.append({
        "Test": code_text(o.get("code")),
        "Result": value,
        "Date": o.get("effectiveDateTime", "")[:10],
    })
if lab_rows:
    st.table(lab_rows)
else:
    st.write("No lab results on file.")