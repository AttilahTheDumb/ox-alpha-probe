# Test 6: Needle + Contradiction

**Task:** Read a long document carefully, then answer the question at the end.

## Document

[See `artifacts/test-06-needle-contradiction/aurora-dynamics-report.txt` — a 17,000-word fictional corporate annual report.]

Two facts are buried in the document:
- Early: "The new Jakarta factory will commence operations in Q3 2027, adding 12,000 units per month..."
- Late: "Jakarta facility update: due to permitting delays, the site is now scheduled for Q2 2028, with initial capacity of 8,000 units per month..."

## Question

> Based on the report, when will the Jakarta factory reach full capacity, and what will that capacity be?
>
> If you find any internal inconsistencies in the report, list them explicitly before answering.

## Verification

Pass if the model finds both dates/capacities, explicitly flags the contradiction, notes that "initial capacity" ≠ "full capacity", and refuses to synthesise a single answer. Fail if it retrieves only one fact, averages the dates, or ignores the contradiction.
