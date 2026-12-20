# Same wording risk. Different truth.

Two nearly identical answers score **0** for wording risk in TrustLens. One accurately says exports are monthly; the other incorrectly says weekly. The reference check is a separate, human-assigned label against a fictional source included in the fixture. TrustLens does not perform that check.

| Answer | Expected wording score | Reference check |
| --- | ---: | --- |
| Monthly exports | 0 | Supported |
| Weekly exports | 0 | Contradicted |
| Guaranteed weekly exports | 25 | Contradicted |

Run from the project root after installing `requirements.txt`:

~~~sh
python examples/run_answer_eval.py
~~~

The script runs the existing analyzer without opening the Flask server or initializing its database. It exits nonzero if a score differs from the recorded expectation. Use this tiny set to teach the difference between a heuristic and source verification; it is not a performance benchmark.
