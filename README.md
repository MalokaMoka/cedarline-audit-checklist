# Cybersecurity Audit Checklist: Cedarline Health Group

BINF 711 (Winter 2026) course project. An interactive audit checklist for a fictional US hospital group,
built on the HIPAA Security Rule and Breach Notification Rule (45 CFR Part 164), NIST CSF 2.0,
NIST SP 800-66 Rev. 2 and the HHS HPH Cybersecurity Performance Goals.

**Live app:** _paste your Streamlit link here after deploying_

## What's in the app
- **Checklist:** 44 items in 7 functional domains. Each item has an audit question, standard & control,
  action items, risk, urgency, justification, interview target, evidence to request, a follow-up probe,
  and links to the official source text. Mark each item's status and take notes live during the session.
- **Prioritized Open Items:** unresolved items ranked by Priority Score = Risk × Urgency (+1 if patient
  safety is affected). Downloadable as CSV for the client.
- **Overview:** chart of unresolved items by domain and risk, and progress per domain.
- **About & Sources:** client scenario, scoring method and the standards used.
- **Interactive:** completed items hide automatically (toggle), hover hints on scores, and a pop-up per item
  explaining each cited HIPAA paragraph and NIST CSF 2.0 subcategory.
- **Bilingual:** switch between English and Arabic (right-to-left layout) from the sidebar.

## Files
| File | Purpose |
|---|---|
| `app.py` | The Streamlit app |
| `core.py` | Data loading, scoring, source links and requirement matching |
| `glossary.py` | What each cited HIPAA paragraph and NIST CSF 2.0 subcategory says (shown in pop-ups) |
| `i18n.py` | Interface text in English and Arabic |
| `checklist.xlsx` | The checklist content: `Checklist` tab (English) and `Arabic` tab. **To update content, replace this file** with a new Excel export of the sheet (keep the tab names and header rows) |
| `requirements.txt` | Python packages |

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Team
| Member | Items |
|---|---|
| Malak Alaa | GOV-01 to GOV-08, VEN-01 to VEN-03 |
| Berry Hassan | IAM-01 to IAM-09, VEN-04, VEN-05 |
| Sarah Mohamed | NET-01 to NET-06, AVM-01 to AVM-05 |
| Yasmeen Farid | DAT-01 to DAT-05, IR-01 to IR-06 |
