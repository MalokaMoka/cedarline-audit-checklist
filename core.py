"""Data logic for the audit checklist app (no Streamlit imports, so it can be tested on its own)."""
from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

ECFR = "https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164"
SOURCE_URLS = {
    "NIST CSF 2.0 (Appendix A)": "https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf",
    "NIST SP 800-66r2": "https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-66r2.pdf",
    "HHS HPH Cybersecurity Performance Goals": "https://hhscyber.hhs.gov/cybersecurity-performance-goals.html",
    "HHS HC3 Help-Desk Sector Alert": "https://www.hhs.gov/sites/default/files/help-desk-social-engineering-sector-alert-tlpclear.pdf",
}

# Real-incident sources, shown on any item whose Justification mentions the incident.
INCIDENT_SOURCES = {
    "Change Healthcare": [
        ("Witty written testimony, House Energy & Commerce, May 1, 2024 (PDF)",
         "https://docs.house.gov/meetings/IF/IF02/20240501/117242/HHRG-118-IF02-Wstate-WittyS-20240501-U5.pdf"),
        ("Senate Finance hearing transcript, May 1, 2024 (GovInfo)",
         "https://www.govinfo.gov/content/pkg/CHRG-118shrg63595/html/CHRG-118shrg63595.htm"
         "#:~:text=not%20protected%20by%20multifactor%20authentication"),
    ],
}

RISK_POINTS = {"High": 3, "Medium": 2, "Low": 1}
URGENCY_POINTS = {"Immediate": 4, "1–2 Weeks": 3, "1–3 Months": 2, "3–6 Months": 1}
STATUSES = ["Not Assessed", "Open", "Partially met", "Completed", "N/A"]
RESOLVED = {"Completed", "N/A"}          # hidden from the checklist when "Hide completed" is on
GAPS = {"Open", "Partially met"}          # confirmed gaps: the only items on the prioritized roadmap
# What the law says about each item's core control (see the About tab for the rule used).
LEGAL_BASES = ["HIPAA Required", "HIPAA Addressable", "Recommended practice"]

# Column names exactly as they appear in the "Checklist" sheet header row.
REQUIRED = ["ID", "Domain", "Status", "TL;DR", "Audit Question", "Risk", "Urgency",
            "Standard & Control", "Associated Action Items", "Justification", "Owner"]
OPTIONAL = ["Interview Target", "Evidence to Request", "Follow-up Probe",
            "Patient Safety Impact", "Audit Notes / Findings",
            "Legal Basis", "HIPAA Actually Requires", "Beyond HIPAA (Recommended)"]


def _norm_dash(s: str) -> str:
    """Accept '1-2 Weeks' typed with a plain hyphen as well as the en dash."""
    return re.sub(r"(\d)\s*[-–]\s*(\d)", r"\1–\2", s.strip())


def priority(risk: str, urgency: str, safety: str) -> int:
    return (RISK_POINTS.get(str(risk).strip(), 0) * URGENCY_POINTS.get(_norm_dash(str(urgency)), 0)
            + (1 if str(safety).strip().lower() == "yes" else 0))


def ecfr_url(section: str) -> str:
    """section like '164.312' -> eCFR URL in the right subpart."""
    n = int(section.split(".")[1])
    sub = "C" if 302 <= n <= 318 else "D" if 400 <= n <= 414 else "E" if 500 <= n <= 534 else None
    if sub is None:
        return f"https://www.ecfr.gov/current/title-45/section-{section}"
    return f"{ECFR}/subpart-{sub}/section-{section}"


# Printed page numbers (from each document's own page headers / table of contents).
# A PDF's physical page = printed page + offset (cover and front-matter pages come first).
CSF_PDF_OFFSET = 5        # CSF 2.0: cover + pages i-iv
SP80066_PDF_OFFSET = 11   # SP 800-66r2: printed p. 30 (§5.1.1) is PDF page 41 (checked in the official PDF)
CSF_PAGE = {}
for _page, _ids in {
    16: "GV.OC GV.RM",
    17: "GV.RR GV.PO GV.OV GV.SC-01 GV.SC-02 GV.SC-03 GV.SC-04",
    18: "GV.SC-05 GV.SC-06 GV.SC-07 GV.SC-08 GV.SC-09 GV.SC-10 ID.AM ID.RA-01",
    19: "ID.RA-02 ID.RA-03 ID.RA-04 ID.RA-05 ID.RA-06 ID.RA-07 ID.RA-08 ID.RA-09 ID.RA-10 ID.IM "
        "PR.AA-01 PR.AA-02 PR.AA-03 PR.AA-04",
    20: "PR.AA-05 PR.AA-06 PR.AT PR.DS PR.PS PR.IR-01",
    21: "PR.IR-02 PR.IR-03 PR.IR-04 DE.CM DE.AE",
    22: "RS.MA RS.AN RS.CO RS.MI RC.RP-01",
    23: "RC.RP-02 RC.RP-03 RC.RP-04 RC.RP-05 RC.RP-06 RC.CO",
}.items():
    for _id in _ids.split():
        CSF_PAGE[_id] = _page
SP80066_PAGE = {"Section 3": 14, "5.1.1": 30, "5.1.2": 35, "5.1.3": 36, "5.1.4": 38, "5.1.5": 41, "5.1.6": 44,
                "5.1.7": 47, "5.1.8": 51, "5.1.9": 54, "5.2.1": 56, "5.2.2": 59, "5.2.3": 61, "5.2.4": 63,
                "5.3.1": 65, "5.3.2": 69, "5.3.3": 71, "5.3.4": 73, "5.3.5": 75, "5.4.1": 77, "5.5.1": 81,
                "5.5.2": 83}


def csf_page(code: str) -> int | None:
    return CSF_PAGE.get(code) or CSF_PAGE.get(code[:5])


def _text_fragment(url: str, phrase: str) -> str:
    """Link that scrolls a web page to (and highlights) the phrase. Unsupported browsers just open the page."""
    from urllib.parse import quote
    # words exactly as they appear on the HHS page (the page spells out "TTPs")
    phrase = {"Detect and Respond to Relevant Threats and TTPs": "Detect and Respond to Relevant Threats"}.get(phrase, phrase)
    return f"{url}#:~:text={quote(phrase, safe='').replace('-', '%2D')}"


def source_links(standards_text: str) -> list[tuple[str, str]]:
    """(label, url) links that open each source AT the cited part, built from 'Standard & Control'.

    - HIPAA: the eCFR section, jumping to the first paragraph cited in it.
    - NIST CSF 2.0 and SP 800-66r2 (PDFs): the exact page (#page=N) of the cited subcategory / section.
    - HHS CPGs: the CPG web page, scrolled to the named goal.
    """
    text = str(standards_text)
    links: list[tuple[str, str]] = []
    seen = set()
    # HIPAA paragraphs: "§164.308(a)(1)(ii)(A)" -> first cited paragraph per section
    for sec, para in re.findall(r"§\s?(164\.\d{3})((?:\([0-9a-zA-Z]+\))*)", text):
        if sec in seen:
            continue
        seen.add(sec)
        # brackets percent-encoded so the link survives Markdown; browsers decode them for the jump
        anchor = ("#p-" + sec + para.replace("(", "%28").replace(")", "%29")) if para else ""
        links.append((f"45 CFR §{sec}{para} (eCFR)", ecfr_url(sec) + anchor))
    # NIST CSF 2.0: one link per page, naming the subcategories on it
    by_page: dict[int, list[str]] = {}
    for code in dict.fromkeys(re.findall(r"[A-Z]{2}\.[A-Z]{2}-\d\d", text)):
        page = csf_page(code)
        if page:
            by_page.setdefault(page, []).append(code)
    for page, codes in by_page.items():
        links.append((f"NIST CSF 2.0 {', '.join(codes)} (p. {page})",
                      f"{SOURCE_URLS['NIST CSF 2.0 (Appendix A)']}#page={page + CSF_PDF_OFFSET}"))
    # NIST SP 800-66r2: one link per cited section
    for line in text.splitlines():
        if "800-66" not in line:
            continue
        for sec in dict.fromkeys(re.findall(r"5\.\d\.\d+|Section 3", line)):
            page = SP80066_PAGE.get(sec)
            if page:
                label = sec if sec.startswith("Section") else f"§{sec}"
                links.append((f"NIST SP 800-66r2 {label} (p. {page})",
                              f"{SOURCE_URLS['NIST SP 800-66r2']}#page={page + SP80066_PDF_OFFSET}"))
    # HHS HPH CPGs: scroll to each named goal
    for line in text.splitlines():
        m = re.search(r"HPH CPG \((Essential|Enhanced)\):\s*(.+)", line)
        if m:
            for goal in [g.strip() for g in m.group(2).split(";") if g.strip()]:
                links.append((f"HHS CPG ({m.group(1)}): {goal}",
                              _text_fragment(SOURCE_URLS["HHS HPH Cybersecurity Performance Goals"], goal)))
    if "HC3" in text:
        links.append(("HHS HC3 Help-Desk Sector Alert (PDF)", SOURCE_URLS["HHS HC3 Help-Desk Sector Alert"]))
    return links


def incident_links(justification: str) -> list[tuple[str, str]]:
    """Official sources for real incidents named in an item's Justification."""
    out: list[tuple[str, str]] = []
    for name, links in INCIDENT_SOURCES.items():
        if name.lower() in str(justification).lower():
            out.extend(links)
    return out


def bullets(text) -> list[str]:
    if pd.isna(text):
        return []
    return [ln.strip().lstrip("•-* ").strip() for ln in str(text).splitlines() if ln.strip()]


def explain(standards_text: str) -> list[tuple[str, str, str]]:
    """Return (code, text, kind) for every requirement cited in 'Standard & Control'.

    kind is 'hipaa', 'csf' (verbatim CSF text) or 'csf-summary'.
    A continuation like '(a)(5)(ii)(A)' after '§164.308(...)' on the same line counts as §164.308.
    """
    from glossary import CSF, HIPAA

    out: list[tuple[str, str, str]] = []
    seen = set()
    for line in str(standards_text).splitlines():
        # Each segment starts at a '§' citation; paragraph continuations in it belong to that section.
        for seg in re.split(r"(?=§)", line):
            m = re.match(r"§\s?(164\.\d{3})", seg)
            if not m:
                continue
            sec = m.group(1)
            for key, text in HIPAA.items():
                ksec, _, para = key.partition("(")
                if ksec != sec or key in seen:
                    continue
                if para:
                    if ("(" + para) not in seg:
                        continue
                elif not re.match(r"§\s?" + re.escape(sec) + r"(?!\()", seg):
                    continue
                seen.add(key)
                out.append((f"45 CFR §{key}", text, "hipaa"))
        for code in re.findall(r"[A-Z]{2}\.[A-Z]{2}-\d\d", line):
            if code in CSF and code not in seen:
                seen.add(code)
                text, verbatim = CSF[code]
                out.append((f"NIST CSF 2.0 {code}", text, "csf" if verbatim else "csf-summary"))
    return out


TEXT_COLS = ["Domain", "TL;DR", "Audit Question", "Standard & Control", "Associated Action Items",
             "Justification", "Interview Target", "Evidence to Request", "Follow-up Probe",
             "HIPAA Actually Requires", "Beyond HIPAA (Recommended)"]


def _read_arabic(xls: pd.ExcelFile) -> pd.DataFrame | None:
    if "Arabic" not in xls.sheet_names:
        return None
    ar = pd.read_excel(xls, sheet_name="Arabic")
    ar.columns = [str(c).strip() for c in ar.columns]
    if "ID" not in ar.columns:
        return None
    ar = ar[ar["ID"].notna()].copy()
    ar["ID"] = ar["ID"].astype(str).str.strip()
    keep = ["ID"] + [c for c in TEXT_COLS if c in ar.columns]
    ar = ar[keep].fillna("")
    return ar.rename(columns={c: c + " (AR)" for c in keep if c != "ID"})


def load_checklist(path: str | Path) -> pd.DataFrame:
    """Read the Excel (or CSV) export of the sheet and return a clean DataFrame.

    If the workbook has an 'Arabic' sheet, its text columns are added as '<column> (AR)'.
    """
    path = Path(path)
    ar = None
    if path.suffix.lower() == ".csv":
        df = pd.read_csv(path)
    else:
        xls = pd.ExcelFile(path)
        sheet = "Checklist" if "Checklist" in xls.sheet_names else xls.sheet_names[0]
        df = pd.read_excel(xls, sheet_name=sheet)
        ar = _read_arabic(xls)
    df.columns = [str(c).strip() for c in df.columns]
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns in the checklist file: {missing}")
    for c in OPTIONAL:
        if c not in df.columns:
            df[c] = ""
    df = df[df["ID"].notna() & (df["ID"].astype(str).str.strip() != "")].copy()
    for c in REQUIRED + OPTIONAL:
        df[c] = df[c].fillna("").astype(str).str.strip()
    df["Urgency"] = df["Urgency"].map(_norm_dash)
    df["Status"] = df["Status"].where(df["Status"].isin(STATUSES), "Not Assessed")
    df["Priority Score"] = [priority(r, u, s) for r, u, s in
                            zip(df["Risk"], df["Urgency"], df["Patient Safety Impact"])]
    if ar is not None:
        df = df.merge(ar, on="ID", how="left")
    for c in TEXT_COLS:
        col = c + " (AR)"
        if col not in df.columns:
            df[col] = ""
        df[col] = df[col].fillna("").astype(str).str.strip()
    return df.reset_index(drop=True)


def prioritized(df: pd.DataFrame) -> pd.DataFrame:
    """Confirmed gaps (Open / Partially met) ordered by urgency (highest first), as the brief requires.

    Within the same urgency: higher Priority Score first (it already includes the patient-safety +1),
    then checklist order.
    """
    open_items = df[df["Status"].isin(GAPS)].copy()
    open_items["_order"] = range(len(open_items))
    open_items["_urgency"] = [URGENCY_POINTS.get(_norm_dash(str(u)), 0) for u in open_items["Urgency"]]
    open_items = open_items.sort_values(["_urgency", "Priority Score", "_order"], ascending=[False, False, True])
    open_items.insert(0, "Rank", range(1, len(open_items) + 1))
    cols = ["Rank", "ID", "Domain", "TL;DR", "Risk", "Urgency", "Patient Safety Impact",
            "Priority Score", "Legal Basis", "Owner", "Status", "Associated Action Items", "Audit Notes / Findings"]
    return open_items[cols]
