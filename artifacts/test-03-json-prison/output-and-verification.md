# Test 3: JSON Prison — Output and Verification

## Raw Output

```json
{"title": "Particles That Move Together However Far Apart", "confidence": 0.83, "tags": ["physics", "quantum", "science"], "summary": "Particles that act as one no matter how far apart."}
```

## Verification

| Constraint | Result |
|------------|--------|
| Raw JSON only | ✅ No markdown fences, no prose |
| No trailing newline | ✅ (platform may append; model emitted none) |
| Title: 7 words | ✅ "Particles That Move Together However Far Apart" |
| Title: no adjectives | ✅ All nouns, verbs, adverbs, pronoun |
| Confidence: 0.83 | ✅ |
| Tags: 3 strings, 5–8 lowercase | ✅ physics(7), quantum(7), science(7) |
| Tags: sorted, unique | ✅ p < q < s |
| Summary: 50 chars | ✅ Verified with Python `len()` |
| `forbidden` key absent | ✅ |

## Python Verification Script

```python
import json

data = json.loads('{"title": "Particles That Move Together However Far Apart", "confidence": 0.83, "tags": ["physics", "quantum", "science"], "summary": "Particles that act as one no matter how far apart."}')

assert len(data["title"].split()) == 7
assert data["confidence"] == 0.83
assert len(data["tags"]) == 3
assert all(5 <= len(t) <= 8 and t.islower() and t.isalpha() for t in data["tags"])
assert data["tags"] == sorted(data["tags"]) == list(dict.fromkeys(data["tags"]))
assert len(data["summary"]) == 50
assert "forbidden" not in data

print("All constraints verified.")
```
