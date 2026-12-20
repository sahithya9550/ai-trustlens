"""Run a fictional factuality contrast against the existing TrustLens analyzer."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from app import analyze_text

def main():
    fixture = json.loads((HERE / "answer-eval.json").read_text(encoding="utf-8"))
    print(fixture["reference"])
    failed = 0
    for case in fixture["cases"]:
        score = analyze_text(case["answer"])["trust_score"]
        expected = case["expected_wording_score"]
        print(f"{case['id']}: wording score {score} (expected {expected}); reference: {case['reference_check']}")
        failed += score != expected
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
