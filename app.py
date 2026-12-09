"""Cybersecurity Audit Checklist: Cedarline Health Group (BINF 711 project).

Run locally:  streamlit run app.py
Data:         checklist.xlsx (the Excel export of the team's sheet, with the 'Checklist' and 'Arabic' tabs).
              Replace that file to update content.
"""
import hashlib
import html
import tempfile
from pathlib import Path

import pandas as pd
import streamlit as st

from core import (GAPS, LEGAL_BASES, RESOLVED, STATUSES, bullets, incident_links, explain, load_checklist, prioritized, priority,
                  source_links)
from i18n import ABOUT, UI, VALUES

DATA_FILE = Path(__file__).parent / "checklist.xlsx"
RISK_HEX = {"High": "#dc2626", "Medium": "#d97706", "Low": "#16a34a"}
LEGAL_STYLE = {"HIPAA Required": ("⚖️", "#1e3a8a"), "HIPAA Addressable": ("⚖️", "#0f766e"),
               "Recommended practice": ("💡", "#6b7280")}
STATUS_ICON = {"Not Assessed": "⬜", "Open": "🟠", "Partially met": "🟡", "Completed": "✅", "N/A": "⚪"}

st.set_page_config(page_title="Cedarline Health Group: Cybersecurity Audit", page_icon="🏥", layout="wide")


@st.cache_data
def _load(path: str, cache_key: str) -> pd.DataFrame:
    return load_checklist(path)


# ---------------- language ----------------
with st.sidebar:
    lang_label = st.radio("Language / اللغة", ["English", "العربية"], horizontal=True, key="lang")
L = "ar" if lang_label == "العربية" else "en"
T = UI[L]


def v(value: str) -> str:
    """Translate a fixed value (status, risk, urgency, yes/no, member) for display."""
    return VALUES.get(L, {}).get(value, value)


def txt(row, col: str) -> str:
    """Item text in the current language, falling back to English if no translation exists."""
    if L == "ar":
        ar = str(row.get(col + " (AR)", "") or "").strip()
        if ar:
            return ar
    return str(row.get(col, "") or "")


if L == "ar":
    st.markdown("""<style>
    [data-testid="stMain"], [data-testid="stSidebar"] {direction: rtl; text-align: right;}
    [data-testid="stMain"] p, [data-testid="stMain"] li, [data-testid="stMain"] h1,
    [data-testid="stMain"] h2, [data-testid="stMain"] h3, [data-testid="stMain"] h4 {text-align: right;}
    [data-testid="stMarkdownContainer"] ul {padding-right: 1.2em; padding-left: 0;}
    [data-testid="stExpander"] summary {direction: rtl;}
    </style>""", unsafe_allow_html=True)

st.markdown("""<style>
.pill {display:inline-block; padding:2px 10px; border-radius:999px; font-weight:600; font-size:0.85rem; color:white;}
.hint {border-bottom:1px dotted #888; cursor:help;}
</style>""", unsafe_allow_html=True)

# ---------------- data ----------------
with st.sidebar:
    st.header("🏥 " + T["client"])
    st.caption(T["client_caption"])
    uploaded = st.file_uploader(T["upload"], type=["xlsx"], help=T["upload_help"])

if uploaded is not None:
    tmp = Path(tempfile.gettempdir()) / "_uploaded_checklist.xlsx"
    tmp.write_bytes(uploaded.getvalue())
    df = _load(str(tmp), uploaded.name + str(uploaded.size))
else:
    # The cache key is the file's content fingerprint, so a newly uploaded checklist.xlsx is always re-read.
    df = _load(str(DATA_FILE), hashlib.md5(DATA_FILE.read_bytes()).hexdigest())

# Live status and notes for this browser session. Stored under keys that are NOT widget keys,
# so hiding an item (or filtering it out) never resets what was entered.
for _, r in df.iterrows():
    st.session_state.setdefault(f"status_{r['ID']}", r["Status"])
    st.session_state.setdefault(f"notes_{r['ID']}", r["Audit Notes / Findings"])


def _sync(store_key: str, widget_key: str):
    st.session_state[store_key] = st.session_state[widget_key]


live = df.copy()
live["Status"] = [st.session_state[f"status_{i}"] for i in live["ID"]]
live["Audit Notes / Findings"] = [st.session_state[f"notes_{i}"] for i in live["ID"]]
live["Priority Score"] = [priority(r, u, s) for r, u, s in
                          zip(live["Risk"], live["Urgency"], live["Patient Safety Impact"])]
live["Domain (shown)"] = [txt(r, "Domain") for _, r in live.iterrows()]

# ---------------- sidebar: progress + filters ----------------
with st.sidebar:
    total = len(live)
    assessed = int((live["Status"] != "Not Assessed").sum())
    st.progress(assessed / total if total else 0.0, text=T["assessed_of"].format(done=assessed, total=total))
    c1, c2, c3 = st.columns(3)
    c1.metric(T["open"], int((live["Status"] == "Open").sum()))
    c2.metric(T["partial"], int((live["Status"] == "Partially met").sum()))
    c3.metric(T["not_assessed"], total - assessed)
    st.metric(T["confirmed_high"], int(((live["Risk"] == "High") & live["Status"].isin(GAPS)).sum()),
              help=T["confirmed_high_help"])
    st.divider()
    hide_resolved = st.toggle(T["hide_resolved"], value=True, help=T["hide_resolved_help"], key="hide_resolved")
    st.subheader(T["filters"])
    domain_order = list(dict.fromkeys(live["Domain"]))
    domain_label = dict(zip(live["Domain"], live["Domain (shown)"]))
    f_domain = st.multiselect(T["domain"], domain_order, format_func=lambda d: domain_label.get(d, d), key="f_domain")
    f_owner = st.multiselect(T["owner"], sorted(live["Owner"].unique()), format_func=v, key="f_owner")
    f_risk = st.multiselect(T["risk"], ["High", "Medium", "Low"], format_func=v, key="f_risk")
    f_status = st.multiselect(T["status"], STATUSES, format_func=v, key="f_status")
    f_legal = st.multiselect(T["legal"], LEGAL_BASES, format_func=v, key="f_legal", help=T["legal_filter_help"])

view = live
if f_domain:
    view = view[view["Domain"].isin(f_domain)]
if f_owner:
    view = view[view["Owner"].isin(f_owner)]
if f_risk:
    view = view[view["Risk"].isin(f_risk)]
if f_status:
    view = view[view["Status"].isin(f_status)]
if f_legal:
    view = view[view["Legal Basis"].isin(f_legal)]

# ---------------- header ----------------
st.title(T["page_title"])
st.markdown(T["header"])

tab_check, tab_prio, tab_dash, tab_about = st.tabs([T["tab_check"], T["tab_prio"], T["tab_dash"], T["tab_about"]])


def pill(value: str, color: str, hover: str = "") -> str:
    title = f' title="{html.escape(hover)}"' if hover else ""
    return f'<span class="pill" style="background:{color}"{title}>{html.escape(value)}</span>'


def legal_pill(basis: str) -> str:
    if not basis:
        return ""
    icon, color = LEGAL_STYLE.get(basis, ("", "#6b7280"))
    return pill(f"{icon} {v(basis)}", color, T["legal_hover"].get(basis, ""))


# ---------------- checklist ----------------
with tab_check:
    if view.empty:
        st.info(T["no_match"])
    shown_any = False
    for domain, items in view.groupby("Domain", sort=False):
        assessed_here = int((items["Status"] != "Not Assessed").sum())
        to_show = items[~items["Status"].isin(RESOLVED)] if hide_resolved else items
        st.subheader(f"{domain_label.get(domain, domain)}  ·  {assessed_here}/{len(items)} {T['assessed_short']}")
        st.progress(assessed_here / len(items))
        for _, r in to_show.iterrows():
            shown_any = True
            iid = r["ID"]
            status = st.session_state[f"status_{iid}"]
            title = f"{STATUS_ICON.get(status, '')} **{iid}** · {txt(r, 'TL;DR')}"
            with st.expander(title):
                st.markdown(f"#### ❓ {txt(r, 'Audit Question')}")
                probe = txt(r, "Follow-up Probe")
                if probe:
                    st.markdown(f"**{T['probe']}:** _{probe}_")

                badges = [
                    f"<b>{T['risk']}:</b> " + pill(v(r["Risk"]), RISK_HEX.get(r["Risk"], "#6b7280")),
                    f"<b>{T['urgency']}:</b> {html.escape(v(r['Urgency']))}",
                    f"<b>{T['safety']}:</b> {html.escape(v(r['Patient Safety Impact']) or '—')}",
                    f"<b>{T['score']}:</b> <span class='hint' title=\"{html.escape(T['score_hover'])}\">"
                    f"{r['Priority Score']}</span>",
                ]
                if r.get("Legal Basis"):
                    badges.insert(0, f"<b>{T['legal']}:</b> " + legal_pill(r["Legal Basis"]))
                st.markdown(" &nbsp;·&nbsp; ".join(badges), unsafe_allow_html=True)
                law, beyond = txt(r, "HIPAA Actually Requires"), txt(r, "Beyond HIPAA (Recommended)")
                if law or beyond:
                    with st.container(border=True):
                        if law:
                            st.markdown(f"⚖️ **{T['law_says']}:** {law}")
                        if beyond:
                            st.markdown(f"💡 **{T['beyond']}:** {beyond}")

                left, right = st.columns(2)
                with left:
                    st.markdown(f"**{T['std']}**")
                    st.markdown("\n".join(f"- {b}" for b in bullets(txt(r, "Standard & Control"))))
                    links = source_links(r["Standard & Control"])
                    if links:
                        st.markdown(f"**{T['source']}:** " + " · ".join(f"[{lbl}]({url})" for lbl, url in links))
                    entries = explain(r["Standard & Control"])
                    if entries:
                        with st.popover(T["explain_btn"]):
                            st.caption(T["explain_note"])
                            for code, text, kind in entries:
                                tag = (f" _({T['csf_verbatim']})_" if kind == "csf"
                                       else f" _({T['csf_summary']})_" if kind == "csf-summary" else "")
                                st.markdown(f"**{code}**{tag}  \n{text}")
                    st.markdown(f"**{T['interview']}:** {txt(r, 'Interview Target') or '—'}")
                    st.markdown(f"**{T['our_owner']}:** {v(r['Owner'])}")
                with right:
                    st.markdown(f"**{T['actions']}**")
                    st.markdown("\n".join(f"- {b}" for b in bullets(txt(r, "Associated Action Items"))))
                    ev = txt(r, "Evidence to Request")
                    if ev:
                        st.markdown(f"**{T['evidence']}:** {ev}")
                st.markdown(f"**{T['why']}:** {txt(r, 'Justification')}")
                inc = incident_links(r["Justification"])
                if inc:
                    st.markdown(f"📰 **{T['incident_src']}:** " + " · ".join(f"[{lbl}]({url})" for lbl, url in inc))

                s1, s2 = st.columns([1, 3])
                wk_s, wk_n = f"w_status_{iid}", f"w_notes_{iid}"
                st.session_state[wk_s] = st.session_state[f"status_{iid}"]
                st.session_state[wk_n] = st.session_state[f"notes_{iid}"]
                s1.selectbox(T["status"], STATUSES, format_func=v, key=wk_s,
                             on_change=_sync, args=(f"status_{iid}", wk_s))
                s2.text_area(T["notes"], key=wk_n, height=80, placeholder=T["notes_ph"],
                             on_change=_sync, args=(f"notes_{iid}", wk_n))
    if not view.empty and not shown_any:
        st.success(T["all_hidden"])


def localize(table: pd.DataFrame) -> pd.DataFrame:
    out = table.copy()
    if L == "ar":
        by_id = live.set_index("ID")
        for col in ["Domain", "TL;DR", "Associated Action Items"]:
            if col in out.columns:
                out[col] = [txt(by_id.loc[i], col) for i in out["ID"]]
        for col in ["Risk", "Urgency", "Patient Safety Impact", "Owner", "Status", "Legal Basis"]:
            if col in out.columns:
                out[col] = out[col].map(v)
    return out.rename(columns=T["col"])


# ---------------- prioritized ----------------
with tab_prio:
    roadmap = prioritized(live)
    st.markdown(T["prio_intro"])
    if roadmap.empty:
        st.info(T["no_gaps"])
    else:
        st.markdown(f"#### {T['top3']}")
        cols = st.columns(3)
        by_id = live.set_index("ID")
        for col, (_, r) in zip(cols, roadmap.head(3).iterrows()):
            with col.container(border=True):
                st.markdown(f"**#{r['Rank']} · {r['ID']}**  \n{txt(by_id.loc[r['ID']], 'TL;DR')}")
                st.markdown(pill(v(r["Risk"]), RISK_HEX.get(r["Risk"], "#6b7280"))
                            + f" &nbsp; {html.escape(v(r['Urgency']))} &nbsp; "
                            + f"<span class='hint' title=\"{html.escape(T['score_hover'])}\">"
                              f"{T['score']}: {r['Priority Score']}</span>", unsafe_allow_html=True)
        shown = localize(roadmap)
        st.dataframe(shown, hide_index=True, use_container_width=True,
                     column_config={T["col"]["Associated Action Items"]: st.column_config.TextColumn(width="large"),
                                    T["col"]["TL;DR"]: st.column_config.TextColumn(width="medium")})
        st.download_button(T["dl_roadmap"], shown.to_csv(index=False).encode("utf-8-sig"),
                           file_name="cedarline_prioritized_open_items.csv", mime="text/csv")
    pending = live[live["Status"] == "Not Assessed"]
    if not pending.empty:
        st.caption(T["not_assessed_note"].format(n=len(pending), ids=", ".join(pending["ID"])))
    full = live.drop(columns=[c for c in live.columns if c.endswith("(AR)") or c == "Domain (shown)"])
    st.download_button(T["dl_full"], full.to_csv(index=False).encode("utf-8-sig"),
                       file_name="cedarline_checklist_session.csv", mime="text/csv")

# ---------------- overview ----------------
with tab_dash:
    unresolved = live[live["Status"].isin(GAPS)]
    risks = ["High", "Medium", "Low"]
    counts = (unresolved.groupby(["Domain (shown)", "Risk"]).size().unstack(fill_value=0)
              .reindex(columns=risks, fill_value=0))
    counts = counts.reindex([domain_label[d] for d in domain_order], fill_value=0)
    counts.columns = [v(c) for c in counts.columns]
    st.markdown(f"#### {T['dash_open_by_domain']}")
    st.bar_chart(counts, color=[RISK_HEX[r] for r in risks], horizontal=True)
    st.markdown(f"#### {T['dash_legal']}")
    st.caption(T["dash_legal_note"])
    lc = st.columns(len(LEGAL_BASES))
    for col, basis in zip(lc, LEGAL_BASES):
        col.metric(f"{LEGAL_STYLE[basis][0]} {v(basis)}", int((unresolved["Legal Basis"] == basis).sum()),
                   help=T["legal_hover"][basis])
    st.markdown(f"#### {T['dash_progress']}")
    for d in domain_order:
        part = live[live["Domain"] == d]
        n_done = int((part["Status"] != "Not Assessed").sum())
        st.progress(n_done / len(part), text=f"{domain_label[d]}: {n_done}/{len(part)}")

# ---------------- about ----------------
with tab_about:
    st.markdown(ABOUT[L])
    st.caption(T["session_note"])
