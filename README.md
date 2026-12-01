# fair-patient-summary
# FHIR Patient Summary

A small Python app that pulls patient data from a public FHIR R4 server and displays it on a webpage.


## Why I built this

I'm a Senior Technical Program Manager in healthcare IT. After taking a FHIR course, I wanted to practice with real FHIR data, so I better understand what the engineers on my projects work with: how resources are structured, how a server returns them, and what real-world data quality looks like.

## What it does

- Queries a public FHIR R4 test server (SMART Health IT) for `Patient` resources
- Parses the FHIR `Bundle` response and extracts each patient's ID, name, gender, and birth date
- Displays the results in a table on a simple web page built with Streamlit

All data is synthetic. No real patient information (PHI) is used.

## What I learned

- **FHIR search returns a Bundle.** A search like `GET /Patient?_count=5` returns a `Bundle` resource, with each patient inside the `entry` list.
- **Fields are often nested or missing.** A patient's name is a list of `HumanName` objects, each with a `given` list and a `family` string, so the code reads it defensively.
- **Public test data is messy.** Some records on the open server have no name or birth date. Handling incomplete records is part of any real FHIR integration.

## How to run it

Requires Python 3.

```
pip3 install requests streamlit
python3 -m streamlit run hello_fhir.py
```

The page opens in your browser at `http://localhost:8501`.

## Tech

- Python 3
- `requests` for calling the FHIR REST API
- Streamlit for the web page
- FHIR server: https://r4.smarthealthit.org

## Next steps

- [ ] Filter out patients with incomplete records
- [ ] Select a patient to view their medications (`MedicationRequest`), allergies (`AllergyIntolerance`), and lab results (`Observation`)
- [ ] Add an AI-generated plain-language summary of the patient's record