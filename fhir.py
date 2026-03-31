import httpx

FHIR_BASE = "https://hapi.fhir.org/baseR4"

def get_patient(patient_id: str) -> dict:
    response = httpx.get(f"{FHIR_BASE}/Patient/{patient_id}")
    response.raise_for_status()
    return response.json()