"""Validate the evidence index against the original committed objects."""
import hashlib
import json
from pathlib import Path
import subprocess

import jsonschema

root = Path(__file__).resolve().parents[1]
data = json.loads((root / "research/historical.json").read_text())
schema = json.loads((root / "research/results.schema.json").read_text())
jsonschema.validate(data, schema)
assert [t["test"] for t in data["tests"]] == list(range(1, 8))
for test in data["tests"]:
    for artifact in test["evidence"]:
        original = subprocess.check_output(["git", "show", f'{data["source_commit"]}:{artifact["path"]}'], cwd=root)
        assert hashlib.sha256(original).hexdigest() == artifact["sha256"], artifact["path"]
    assert (root / test["prompt"]).is_file()
print("Seven historical verdicts validated against their original evidence index")
