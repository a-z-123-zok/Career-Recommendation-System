"""AI-Based Career Recommendation System - Streamlit app (run: py -m streamlit run main.py)."""
import os
from html import escape

import streamlit as st

import database as db
from career_data import (CAREERS, INTERESTS, QUALIFICATIONS, SKILLS, SUBJECTS, WORK_STYLES,
                         search_careers)
from recommendation import recommend, summarize
from report import build_html_report, build_text_report

BASE = os.path.dirname(os.path.abspath(__file__))
PAGES = ["Home", "Assessment", "Career Library", "Previous Records"]

st.set_page_config(page_title="Career Compass", page_icon="🧭", layout="wide")
db.init_db()  # creates career_records.db if it is missing


def load_css():
    try:
        with open(os.path.join(BASE, "assets", "style.css"), encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except OSError:
        st.warning("Style file assets/style.css not found; showing default look.")


def chips(items, cls=""):
    return "".join(f"<span class='chip {cls}'>{escape(i)}</span>" for i in items)


def go(page):
    st.session_state.page = page


def career_card(r, rank):
    c = r["career"]
    hit = [s for s in c["skills"] if s in r["matched_skills"]]
    miss = [s for s in c["skills"] if s not in r["matched_skills"]]
    st.markdown(f"""<div class='card top'><span class='score'>{r['score']}%</span>
    <div class='rank'>Rank {rank} &nbsp;|&nbsp; {escape(c['category'])}</div><h3>{escape(c['name'])}</h3>
    <div class='bar'><div style='width:{r['score']}%'></div></div>
    <p>{escape(c['description'])}</p>
    <div class='lbl'>Required skills (highlighted: you have these)</div>{chips(hit, 'hit')}{chips(miss)}
    <div class='lbl'>Relevant subjects</div>{chips(c['subjects'], 'alt')}
    <div class='lbl'>Future scope</div><p>{escape(c['scope'])}</p></div>""", unsafe_allow_html=True)


# ---------------------------------------------------------------- pages
def page_home():
    st.markdown("""<div class='hero'><span class='badge'>Rule-based scoring engine</span>
    <h1>Find the career that fits you.</h1>
    <p>Answer a short assessment about your subjects, skills and working style. We compare your answers
    with 10 careers and show your three best matches, with the skills to build next.</p></div>""",
                unsafe_allow_html=True)
    st.button("Start assessment", on_click=go, args=("Assessment",))
    st.write("")
    saved = len(db.get_all_students())
    cols = st.columns(3)
    for col, (n, t) in zip(cols, [(len(CAREERS), "careers compared"), (len(SKILLS), "skills assessed"),
                                  (saved, "assessments saved")]):
        col.markdown(f"<div class='stat'><b>{n}</b><span>{t}</span></div>", unsafe_allow_html=True)
    st.subheader("How it works")
    steps = [("Tell us about you", "Fill in your details, subjects, skills and interests."),
             ("Get ranked matches", "Each career is scored out of 100 using fixed rules."),
             ("Read and save", "Review your top three, then download your report.")]
    for col, (t, d) in zip(st.columns(3), steps):
        col.markdown(f"<div class='step'><b>{t}</b><p>{d}</p></div>", unsafe_allow_html=True)
    st.subheader("Career categories")
    cats = {}
    for c in CAREERS:
        cats.setdefault(c["category"], []).append(c["name"])
    for cat, names in cats.items():
        st.markdown(f"**{cat}** &nbsp; {chips(names)}", unsafe_allow_html=True)
    st.caption("Scores come from weighted rules: skills 45, interests 25, subjects 25, work style 5. "
               "This is not a trained AI model.")


def page_assessment():
    st.title("Student assessment")
    st.write("Fields marked * are required.")
    with st.form("assessment"):
        c1, c2 = st.columns(2)
        name = c1.text_input("Full name *", placeholder="e.g. Ali Khan")
        age = c2.number_input("Age *", min_value=10, max_value=60, value=18, step=1)
        qual = c1.selectbox("Educational qualification *", QUALIFICATIONS)
        style = c2.selectbox("Preferred working style *", WORK_STYLES)
        fav = c1.selectbox("Favorite subject *", SUBJECTS)
        strong = c2.selectbox("Strongest subject *", SUBJECTS, index=1)
        skills = st.multiselect("Your skills * (choose at least 2)", SKILLS)
        interests = st.multiselect("Career interests * (choose at least 1)", INTERESTS)
        submitted = st.form_submit_button("Get my recommendations")

    if submitted:
        errors = []
        if len(name.strip()) < 2 or not any(ch.isalpha() for ch in name):
            errors.append("Enter your full name (letters, at least 2 characters).")
        if len(skills) < 2:
            errors.append("Choose at least 2 skills.")
        if not interests:
            errors.append("Choose at least 1 career interest.")
        if errors:
            for e in errors:
                st.error(e)
        else:
            profile = {"name": name.strip(), "age": int(age), "qualification": qual,
                       "favorite_subject": fav, "strongest_subject": strong, "skills": skills,
                       "interests": interests, "working_style": style}
            results = recommend(profile)
            try:
                sid = db.insert_student(profile, summarize(results))
                st.session_state.last = {"profile": profile, "results": results, "id": sid}
                st.success(f"Assessment saved as record #{sid}.")
            except Exception as exc:  # database problems should not crash the app
                st.session_state.last = {"profile": profile, "results": results, "id": None}
                st.error(f"Could not save to the database: {exc}")

    last = st.session_state.get("last")
    if last:
        st.subheader(f"Top 3 careers for {last['profile']['name']}")
        for i, r in enumerate(last["results"], 1):
            career_card(r, i)
        d1, d2, _ = st.columns([1, 1, 2])
        d1.download_button("Download report (.txt)", build_text_report(last["profile"], last["results"]),
                           file_name=f"career_report_{last['profile']['name'].replace(' ', '_')}.txt",
                           mime="text/plain")
        d2.download_button("Download report (.html)", build_html_report(last["profile"], last["results"]),
                           file_name=f"career_report_{last['profile']['name'].replace(' ', '_')}.html",
                           mime="text/html")


def page_library():
    st.title("Career library")
    q = st.text_input("Search careers", placeholder="Try: python, design, biology, finance")
    found = search_careers(q)
    if not found:
        st.info("No careers match that search. Try a skill, subject or career name.")
    st.caption(f"Showing {len(found)} of {len(CAREERS)} careers")
    for c in found:
        with st.expander(f"{c['name']}  -  {c['category']}"):
            st.write(c["description"])
            a, b = st.columns(2)
            a.markdown("**Responsibilities**")
            for r in c["responsibilities"]:
                a.markdown(f"- {r}")
            b.markdown(f"**Required education**\n\n{c['education']}")
            st.markdown("**Necessary skills**", help="Skills the rule engine looks for")
            st.markdown(chips(c["skills"]), unsafe_allow_html=True)
            st.markdown("**Relevant subjects**")
            st.markdown(chips(c["subjects"], "alt"), unsafe_allow_html=True)
            st.markdown(f"**Future opportunities**\n\n{c['scope']}")


def page_records():
    st.title("Previous records")
    q = st.text_input("Search records", placeholder="Name, skill, qualification or career")
    rows = db.search_students(q) if q.strip() else db.get_all_students()
    if not rows:
        st.info("No records yet. Complete an assessment and it will appear here."
                if not q.strip() else "No records match your search.")
        return
    st.caption(f"{len(rows)} record(s)")
    for r in rows:
        with st.expander(f"#{r['student_id']}  {r['student_name']}  -  {r['assessment_date']}"):
            st.markdown(f"**Recommended:** {r['recommended_careers']}")
            st.write(f"Age {r['age']} | {r['qualification']} | Working style: {r['working_style']}")
            st.write(f"Favorite subject: {r['favorite_subject']} | Strongest: {r['strongest_subject']}")
            st.write(f"Skills: {r['skills']}")
            st.write(f"Interests: {r['interests']}")
            if st.button("Delete record", key=f"del{r['student_id']}"):
                db.delete_student(r["student_id"])
                st.rerun()


# ---------------------------------------------------------------- layout
load_css()
if "page" not in st.session_state:
    st.session_state.page = "Home"
with st.sidebar:
    st.markdown("<div class='brand'>Career Compass</div><div class='brand-sub'>Career recommendation system</div>",
                unsafe_allow_html=True)
    st.radio("Navigate", PAGES, key="page", label_visibility="collapsed")
    st.caption("Rule-based engine, SQLite storage")

{"Home": page_home, "Assessment": page_assessment, "Career Library": page_library,
 "Previous Records": page_records}[st.session_state.page]()
