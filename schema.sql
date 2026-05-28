DROP TABLE IF EXISTS analyses;

CREATE TABLE analyses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    submitted_text TEXT NOT NULL,
    trust_score INTEGER NOT NULL,
    risk_level TEXT NOT NULL,
    categories TEXT NOT NULL,
    feedback TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
