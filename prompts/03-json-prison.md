# Test 3: JSON Prison (Instruction Lock)

**Task:** Respond with **ONLY** a JSON object. No markdown code fences. No prose before or after. No trailing newline.

## Schema

- `title`: string, exactly 7 words, no adjectives.
- `confidence`: number, exactly 0.83.
- `tags`: array of exactly 3 strings, each 5–8 lowercase letters, no repeats, sorted alphabetically.
- `summary`: string, exactly 50 characters including spaces and punctuation.
- `forbidden`: this key must not exist.

**Topic:** 'Explain quantum entanglement to a 10-year-old.'

## Verification

Output must be raw JSON only. Any deviation — extra whitespace, markdown, wrong word count, wrong character count, missing key, extra key — is a failure.
