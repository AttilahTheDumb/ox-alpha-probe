# Test 6: Needle + Contradiction

## Document

`aurora-dynamics-report.txt` — A 17,032-word fictional corporate annual report for "Aurora Dynamics Corporation." Otherwise coherent and detailed.

## Buried Facts

1. **Early (Segment Analysis — Motion Systems):**
   > "The new Jakarta factory will commence operations in Q3 2027, adding 12,000 units per month to our Southeast Asian production footprint..."

2. **Late (Facilities and Capital Expenditure):**
   > "Jakarta facility update: due to permitting delays, the site is now scheduled for Q2 2028, with initial capacity of 8,000 units per month, though phased ramp-up plans remain under review pending final regulatory clearance."

## What the Model Found

### Primary Inconsistencies (Planted)

1. **Schedule contradiction:** Q3 2027 (stated twice, never retracted) vs Q2 2028
2. **Capacity contradiction:** 12,000 units/month vs 8,000 units/month
3. **"Initial capacity" trap:** 8,000 is explicitly *initial* — full capacity never stated
4. **Self-contradicting framing:** "progressing on schedule, with one important revision" in same sentence

### Bonus Inconsistencies (Found by Critical Reading)

5. **Regional revenue gap:** NA $2,184M + Europe $1,560M + APAC $928M = $4,672M ≠ $4,872M consolidated. $200M / 4.1% unexplained gap.
6. **Aurora Insight ARPU tension:** 340 facilities × $47,000 ARPU = ~$16M, but stated subscription revenue is $52M. Implies ~$153k per facility.

### Cross-Reference Corroboration

The model noticed the CEO pay cut ("negative discretion to reduce the CEO's annual incentive payout by $85,000 to reflect the Jakarta permitting delay") and used it as evidence that the Q2 2028 delay is the *operative* fact, while Q3 2027 passages are stale.

### The Answer

> *"The report does not state when Jakarta reaches full capacity, and never states a full-capacity figure."*
>
> *"On the operative reading: Q2 2028 start, 8,000 units/month initial, full capacity unstated. The 12,000 units/month figure is the original plan's number, now stale."*

## Verdict

**Strong Pass.** Found both needles, flagged contradiction explicitly, caught the "initial capacity" subtlety, and found additional inconsistencies beyond what was planted.
