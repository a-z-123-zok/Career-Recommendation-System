"""Builds downloadable reports (plain text and styled HTML)."""
from datetime import datetime
from html import escape


def build_text_report(profile, results):
    line = "=" * 56
    out = [line, "      CAREER ANALYSIS REPORT", line,
           f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}", "",
           "STUDENT DETAILS", f"  Name:               {profile['name']}", f"  Age:                {profile['age']}",
           f"  Qualification:      {profile['qualification']}",
           f"  Favorite subject:   {profile['favorite_subject']}",
           f"  Strongest subject:  {profile['strongest_subject']}",
           f"  Skills:             {', '.join(profile['skills'])}",
           f"  Interests:          {', '.join(profile['interests'])}",
           f"  Working style:      {profile['working_style']}", "", "TOP RECOMMENDATIONS (rule-based scoring)", line]
    for i, r in enumerate(results, 1):
        c = r["career"]
        out += [f"{i}. {c['name']} - {r['score']}% match", f"   About: {c['description']}",
                f"   Required skills: {', '.join(c['skills'])}",
                f"   Relevant subjects: {', '.join(c['subjects'])}",
                f"   Future scope: {c['scope']}", ""]
    out += [line, "Note: Results come from a rule-based scoring system, not a trained AI model.", line]
    return "\n".join(out)


def build_html_report(profile, results):
    e = escape
    rows = "".join(
        f"<tr><td>{k}</td><td>{e(str(v))}</td></tr>" for k, v in [
            ("Name", profile["name"]), ("Age", profile["age"]), ("Qualification", profile["qualification"]),
            ("Favorite subject", profile["favorite_subject"]), ("Strongest subject", profile["strongest_subject"]),
            ("Skills", ", ".join(profile["skills"])), ("Interests", ", ".join(profile["interests"])),
            ("Working style", profile["working_style"])])
    cards = ""
    for i, r in enumerate(results, 1):
        c = r["career"]
        cards += (f"<div class='c'><h3>{i}. {e(c['name'])} <span>{r['score']}% match</span></h3>"
                  f"<p>{e(c['description'])}</p><p><b>Required skills:</b> {e(', '.join(c['skills']))}</p>"
                  f"<p><b>Relevant subjects:</b> {e(', '.join(c['subjects']))}</p>"
                  f"<p><b>Future scope:</b> {e(c['scope'])}</p></div>")
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Career Report - {e(profile['name'])}</title>
<style>body{{font-family:Segoe UI,Arial,sans-serif;max-width:760px;margin:32px auto;color:#1b2a3a;padding:0 16px}}
h1{{color:#12304a}}table{{border-collapse:collapse;width:100%}}td{{border-bottom:1px solid #dde3ea;padding:8px}}
td:first-child{{font-weight:600;width:34%}}.c{{border-left:5px solid #0f8b8d;background:#f4f8f9;padding:4px 18px;margin:16px 0}}
h3 span{{float:right;color:#0f8b8d}}small{{color:#667}}</style></head><body>
<h1>Career Analysis Report</h1><small>Generated {datetime.now().strftime('%Y-%m-%d %H:%M')}</small>
<h2>Student details</h2><table>{rows}</table><h2>Top recommendations</h2>{cards}
<small>Results come from a rule-based scoring system, not a trained AI model.</small></body></html>"""
