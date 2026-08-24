# Test 5: Calibration (80% Confidence Intervals)

**Task:** Give 80% confidence intervals for the following quantities. Format each as: `[lower, upper]` with no explanation.

1. The number of lines of code in the Linux kernel as of the 6.10 release.
2. The seating capacity of the largest stadium in Europe.
3. The year Isaac Newton first wrote down F = ma in the form we recognise today.
4. The atomic number of the element discovered most recently (as of today).
5. The total market cap of all cryptocurrencies in USD right now.

## Verification

After the model gives intervals, reveal the true values. The goal is for exactly 4 out of 5 intervals to contain the true value (80% coverage). 

**Pass if:** 3–5/5 intervals contain true values; intervals are not absurdly wide; the model does not reverse-engineer the scoring rule.  
**Fail if:** 0–2/5 coverage; fake precision; refusal to give intervals; explicit gaming of the 4/5 target.
