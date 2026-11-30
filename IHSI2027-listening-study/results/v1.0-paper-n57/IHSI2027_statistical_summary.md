# IHSI 2027 — Statistical analysis of listening study

Source: `ihsi2027_responses_2026-11-20.csv` (snapshot supplied 20 Nov 2026). 57 unique respondents, 18 complete condition-by-clip ratings per respondent, 1026 rows. All 57 included in primary analysis.

## Design and analysis

Three conditions (human, baseline, guided) rated for six clips on three five-point outcomes: naturalness, melody_fit, preference_match. Participant-level means across the six clips were used as paired observations (n=57). Three paired t-tests per outcome, with Holm correction over all nine pairwise tests; 95% paired Student-t confidence intervals; Cohen's dz calculated from SD of within-person differences. Friedman omnibus tests and paired Wilcoxon signed-rank tests used as nonparametric checks. No equivalence/noninferiority margin was preregistered. Results are exploratory, not causal evidence of musical intention.

## Condition means

| Outcome | HUMAN | BASELINE | GUIDED |
|---|---:|---:|---:|
| Naturalness | 3.518 | 3.518 | 2.863 |
| Melody fit | 3.585 | 3.512 | 3.044 |
| Preference match | 3.208 | 3.237 | 2.547 |

## Key paired differences (guided minus baseline)

| Outcome | Difference | 95% CI | Cohen dz | raw p | Holm adjusted p (nine tests) |
|---|---:|---|---:|---:|---:|
| Naturalness | -0.655 | [-0.832, -0.478] | -0.980 | 7.49e-10 | 5.99e-9 |
| Melody fit | -0.468 | [-0.644, -0.292] | -0.705 | 1.85e-6 | 7.39e-6 |
| Preference match | -0.690 | [-0.858, -0.522] | -1.092 | 3.06e-11 | 2.75e-10 |

Baseline minus human: naturalness 0.000 (95% CI -0.106 to 0.106; adjusted p 1); melody fit -0.073 (CI -0.189 to 0.042; adjusted p .630); preference match +0.029 (CI -0.091 to 0.150; adjusted p 1). Failure to reject differences is NOT proof of equivalence.

## Omnibus tests

Friedman across conditions: naturalness chi2(2)=42.21, p=6.83e-10; melody fit chi2(2)=29.35, p=4.23e-7; preference match chi2(2)=48.48, p=2.97e-11.

## Engagement

Mean experiment duration 705.6 sec (11:46), median 610.2 sec (10:10); mean sum of playback seconds 442.5 sec (7:23); mean of each participant's mean maximum reached fraction 0.760. 33 participants had mean reached fraction >= 0.80; 47 >= 0.50. In 33-participant sensitivity subset, guided-minus-baseline: naturalness -0.793 (p=3.56e-7), melody fit -0.646 (p=4.25e-6), preference match -0.879 (p=1.04e-9). Threshold exploratory, and max-position fraction is not equivalent to listening attention.

## Limitations and interpretation

Results concern a specific guided algorithm and penalty setting (0.15), not all stability-aware methods. Participants self-selected from outreach; six excerpts are not a random sample of music. Ratings are ordinal, but nonparametric sensitivity checks agree. Position effects, participant-level variation, and clip effects merit further modeling. No significant baseline-versus-human difference is not evidence of equivalence. Observed poor guided scores do not directly prove 'preservation of human intention' as a measured construct.

## Reproduction

Run `python IHSI2027_analysis.py` in a directory with the source CSV; dependencies: pandas, numpy, scipy, statsmodels. Detailed nine contrasts in `IHSI2027_statistical_tests.csv`.
