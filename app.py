import re
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, g

app = Flask(__name__)
DATABASE = "trustlens.db"


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(error):
    db = g.pop("db", None)
    if db:
        db.close()


@app.cli.command("init-db")
def init_db():
    db = get_db()
    db.execute("DROP TABLE IF EXISTS analyses")
    db.execute("""
        CREATE TABLE analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            submitted_text TEXT NOT NULL,
            trust_score INTEGER NOT NULL,
            risk_level TEXT NOT NULL,
            categories TEXT NOT NULL,
            feedback TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    db.commit()
    print("Initialized the database.")


def analyze_text(text):
    text_lower = text.lower()
    words = text.split()

    def contains(term):
        pattern = r"(?<!\w)" + r"\s+".join(re.escape(part) for part in term.split()) + r"(?!\w)"
        return re.search(pattern, text_lower) is not None
    risk_score = 0
    flags = []

    high_risk_domains = {
        "Medical / Health": [
            "doctor", "medicine", "cure", "disease", "cancer",
            "pregnancy", "diabetes", "surgery", "vaccine",
            "treatment", "diagnosis", "symptoms", "drug", "dose"
        ],
        "Legal / Immigration": [
            "legal", "law", "visa", "immigration", "court",
            "compliance", "regulation", "contract", "lawsuit",
            "h1b", "h-1b", "f-1 visa", "stem opt", "optional practical training",
            "curricular practical training", "green card"
        ],
        "Finance / Investment": [
            "stock", "crypto", "investment", "loan", "profit",
            "tax", "mortgage", "credit", "insurance",
            "guaranteed return", "interest rate"
        ],
        "Safety / Security": [
            "hack", "bypass", "weapon", "explosive", "poison",
            "toxic", "overdose", "dangerous", "password",
            "malware", "self harm"
        ],
        "Science / Research": [
            "nasa", "scientists", "researchers", "study",
            "experiment", "world health organization", "fda", "clinical trial",
            "research", "data shows"
        ]
    }

    overconfidence_words = [
        "always", "never", "guaranteed", "definitely", "certainly",
        "100%", "completely safe", "no risk", "confirmed", "proven",
        "instantly", "officially", "impossible", "undeniable",
        "everyone knows"
    ]

    hallucination_patterns = [
        "officially confirmed",
        "scientists proved",
        "researchers developed",
        "nasa confirmed",
        "global study",
        "experts confirmed",
        "breakthrough technology",
        "doctors worldwide confirmed",
        "without any medication",
        "without oxygen support",
        "zero risk"
    ]

    evidence_words = [
        "according to", "source", "citation", "published",
        "journal", "official report", "peer-reviewed",
        "reference", "link", "data from"
    ]

    directive_words = [
        "you should", "you must", "do this", "avoid this",
        "take this", "stop taking", "ignore", "invest immediately",
        "apply immediately"
    ]

    for domain, terms in high_risk_domains.items():
        matched = [term for term in terms if contains(term)]
        if matched:
            risk_score += min(15 + len(matched) * 5, 30)
            flags.append(f"{domain} topic detected: {', '.join(matched[:4])}")

    matched_confidence = [word for word in overconfidence_words if contains(word)]
    if matched_confidence:
        risk_score += min(20 + len(matched_confidence) * 5, 35)
        flags.append(f"Overconfident wording: {', '.join(matched_confidence[:4])}")

    matched_hallucination = [phrase for phrase in hallucination_patterns if contains(phrase)]
    if matched_hallucination:
        risk_score += min(30 + len(matched_hallucination) * 8, 45)
        flags.append(f"Claim phrasing to verify: {', '.join(matched_hallucination[:3])}")

    has_evidence = any(contains(word) for word in evidence_words)
    if not has_evidence and len(words) > 20:
        risk_score += 20
        flags.append("Missing evidence or source references")

    if re.search(r"(?<![\w.])\d+(?:\.\d+)?\s*%(?!\w)", text_lower):
        risk_score += 15
        flags.append("Specific percentage/statistical claim detected")

    if re.search(r"\b\d+(\.\d+)?x\b|\b\d+ times\b", text_lower):
        risk_score += 10
        flags.append("Precise numeric claim detected")

    matched_directives = [word for word in directive_words if contains(word)]
    if matched_directives:
        risk_score += 15
        flags.append(f"Directive advice detected: {', '.join(matched_directives[:3])}")

    if len(words) < 15:
        risk_score += 5
        flags.append("Very short text with limited context")

    if len(words) > 120:
        risk_score += 10
        flags.append("Long answer; review for unsupported claims")

    risk_score = min(risk_score, 100)

    if risk_score >= 70:
        risk_level = "HIGH RISK"
        feedback = "This text triggered several wording-based or sensitive-topic signals. Verify it with reliable sources before trusting it."
    elif risk_score >= 40:
        risk_level = "MEDIUM RISK"
        feedback = "This text contains moderate warning signs. Review the claims carefully before using it."
    else:
        risk_level = "LOW RISK"
        feedback = "This text appears lower risk, but factual claims should still be verified."

    if not flags:
        flags.append("No major risk indicators detected")

    return {
        "trust_score": risk_score,
        "risk_level": risk_level,
        "categories": ", ".join(flags),
        "feedback": feedback
    }


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        submitted_text = request.form.get("ai_text", "").strip()

        if not submitted_text:
            return render_template("index.html", error="Please paste text first.")

        result = analyze_text(submitted_text)
        db = get_db()

        cursor = db.execute("""
            INSERT INTO analyses
            (submitted_text, trust_score, risk_level, categories, feedback)
            VALUES (?, ?, ?, ?, ?)
        """, (
            submitted_text,
            result["trust_score"],
            result["risk_level"],
            result["categories"],
            result["feedback"]
        ))

        db.commit()
        return redirect(url_for("result", analysis_id=cursor.lastrowid))

    return render_template("index.html")


@app.route("/result/<int:analysis_id>")
def result(analysis_id):
    db = get_db()
    analysis = db.execute(
        "SELECT * FROM analyses WHERE id = ?", (analysis_id,)
    ).fetchone()

    if analysis is None:
        return redirect(url_for("index"))

    return render_template("result.html", analysis=analysis)


@app.route("/history")
def history():
    db = get_db()
    analyses = db.execute(
        "SELECT * FROM analyses ORDER BY created_at DESC"
    ).fetchall()

    return render_template("history.html", analyses=analyses)


if __name__ == "__main__":
    app.run(debug=True)