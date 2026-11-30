# IHSI 2027 – Human-Centered Listening Study

## When Good Harmony Is Not Enough: Preserving Human Intention in Explainable Music Generation

**Authors:** Josef Pavlíček, Petra Pavlíčková and Irena Štrausová

**Conference:** IHSI 2027 — Paper ID 47

**Research framework:** [HARMONIX](../HARMONIX/) · [Explainable Melody Harmonizer](../Explainable_Melody_Harmonizer/)

**Listening application:** https://ihsi-listening-study.vercel.app/

## Research objective

This study investigates the relationship between computationally plausible harmony, explicit structural guidance and perceived musical quality. It extends the corpus-based evaluation of explainable harmonic decision-making into a human-centered listening experiment. The central question is whether a transparent constraint favoring harmonic stability produces harmonizations that listeners perceive as more natural, better aligned with the melody or more consistent with their stated preferences.

The study does not directly measure the intentions of the original composers. Human-reference harmony is a comparison condition, not a unique correct solution.

### Research questions

- **RQ1:** How does explicit guidance toward harmonic stability change the structure of generated chord sequences?
- **RQ2:** How do listeners evaluate the naturalness and melodic fit of human, baseline, and guided harmonizations?
- **RQ3:** Does a listener's stated preference for harmonic stability relate to their evaluation of the generated harmony?

## Experimental design

Six HookTheory-derived melodic excerpts (24.2–31.4 seconds, mean 27.0 seconds) are presented in three piano-rendered harmonization conditions:

| Condition | Description |
|---|---|
| HUMAN | Human-annotated reference harmony from HookTheory. |
| BASELINE | Corrected EMH scoring model within HARMONIX, without additional structural guidance. |
| GUIDED | The same model with a fixed additional chord-change penalty of 0.15, favoring harmonic persistence. |

BASELINE and GUIDED share the same segmentation and optimization mechanism. The penalty was fixed before the listening experiment, not fitted to participant ratings. GUIDED is neither personalized nor assumed to be superior.

The browser-based repeated-measures experiment randomizes excerpt order and condition presentation. Participants evaluate all 18 variants without seeing the condition identities. Before listening, participants indicate their preference for stable harmony, varied harmony or no particular preference. Each variant is evaluated on three five-point scales:

1. Naturalness and pleasantness.
2. Fit between melody and accompaniment.
3. Match with the listener's stated preference.

Playback-related measures are also recorded. Responses are collected using the deployed web application and Firebase/Firestore.

## Conference analysis — N = 57

The conference manuscript reports 57 anonymous respondents, 1,026 complete variant evaluations and 3,078 individual scale ratings. The convenience sample includes 34 participants without musical training, 13 with basic training and 10 with informal musical experience. Age was optionally reported by 25 participants (18–67 years, median 23).

### Structural results (RQ1)

| Measure | BASELINE | GUIDED |
|---|---:|---:|
| Chord changes across six excerpts | 64 | 19 |

The additional persistence penalty reduced chord changes by **70.3%**. In one excerpt, GUIDED retained a single chord across all 16 segments. HUMAN is not included in this count comparison because its annotation segmentation differs.

### Listening results (RQ2)

Mean ratings on the 1–5 scale, as reported in the conference manuscript:

| Condition | Naturalness | Melody fit | Preference match |
|---|---:|---:|---:|
| HUMAN | 3.52 | 3.58 | 3.21 |
| BASELINE | 3.52 | 3.51 | 3.24 |
| GUIDED | 2.86 | 3.04 | 2.55 |

The analysis uses participant-level paired comparisons, 95% confidence intervals and Holm correction across nine comparisons. GUIDED received significantly lower ratings than BASELINE on all three measures (adjusted p < 0.001). No significant BASELINE–HUMAN differences were detected on these measures; this does not establish statistical equivalence.

A playback-engagement sensitivity analysis involving 33 participants who reached at least 80% playback showed a similar qualitative pattern.

### Listener preferences (RQ3)

The sample included seven listeners preferring stable harmony, 22 preferring varied harmony and 28 expressing no particular preference. Mean GUIDED preference-match ratings were 3.12, 2.36 and 2.55, respectively. These subgroup findings are exploratory, particularly given the small stable-preference group.

### Interpretation and limitations

Structural control is not equivalent to subjective musical quality. An explicit persistence constraint can substantially change harmonic behavior without improving listener satisfaction. The results motivate context-sensitive and interactive guidance that considers melodic phrasing, harmonic function and individual preferences.

The findings are limited by the convenience sample, six short excerpts and a single fixed penalty strength. They do not establish general population preferences or directly measure composer intention.

## Implementation and repository structure

The following paths are based on the currently tracked project files:

```text
IHSI2027-listening-study/
├── README.md
├── scripts/
│   ├── prepare_corpus.py
│   ├── expand_full_corpus.py
│   ├── generate_baselines.py
│   ├── generate_guided.py
│   ├── export_audio.py
│   ├── render_variants.py
│   ├── render_full_piano.py
│   └── publish_to_web.py
└── web/
    ├── README.md
    ├── ADMIN_SETUP.md
    ├── FIREBASE_SETUP.md
    ├── DEPLOY_VERCEL.md
    ├── .env.example
    ├── firestore.rules
    ├── api/
    ├── src/
    ├── scripts/export_firestore.mjs
    └── public/
        ├── corpus.json
        └── audio/
```

The Python scripts support corpus preparation, harmonization, audio rendering and publication of the web manifest. The web application uses React/Vite, Vercel and Firebase/Firestore. The tracked audio directory contains three piano variants for each of the six excerpts.

## Running the application locally

From the repository root, with Node.js and npm installed:

```bash
cd IHSI2027-listening-study/web
npm ci
npm run dev
```

See [web/README.md](web/README.md), [Firebase setup](web/FIREBASE_SETUP.md), [Vercel deployment](web/DEPLOY_VERCEL.md) and [admin setup](web/ADMIN_SETUP.md) for configuration and deployment. Local frontend execution alone does not guarantee working server-side submission or administration endpoints. Configure credentials according to the project documentation; never commit secrets or service-account keys.

## Corpus and experimental workflow

The repository-level [DATASETS.md](../DATASETS.md) defines the canonical shared dataset path:

```text
data/hooktheory/Hooktheory.json.gz
```

Where a lawfully obtained local EMH dataset already exists, the documented shared-data setup command is:

```bash
python scripts/setup_shared_data.py --copy
```

Run this command from the repository root. The original EMH project remains unchanged. `MUSIC_RESEARCH_DATA` may be used by projects supporting the shared-data convention. Verify the IHSI scripts' actual input paths and arguments before regeneration; the exact end-to-end command sequence has not yet been audited for this README.

The workflow consists of corpus selection and preparation, baseline and guided harmonization, piano rendering, manifest publication, randomized listening, response export and statistical analysis.

## Research snapshots and reproducibility status

The conference analysis (N=57) must remain separate from the ongoing extended study. As of 30 November 2026, approximately 80 respondents have been collected according to the study author; the extended dataset has not yet been analyzed or validated here.

The following archival layout is proposed, not yet confirmed as committed:

```text
analysis/                       # Versioned statistical analysis code
results/v1.0-paper-n57/         # Conference tables, summary and figure
results/v2.0-extended-study/    # Future extended analysis
```

Preserve the exact conference input snapshot, analysis code, dependency versions, aggregate outputs and corresponding Git commit. The proposed release tag is `ihsi2027-listening-v1.0-n57`; it has not yet been verified as created. The local `experiments/` directory and compressed experiment backup require an inventory and licensing review before archival. Raw participant exports should be retained in approved access-controlled storage, not published in the public repository. Document a checksum and access procedure for the frozen dataset where appropriate.

The results above are transcribed from the conference manuscript, not independently recalculated for this README. Full computational reproducibility remains pending until the analysis scripts and permitted artifacts are archived and verified.

## License, data rights and privacy

Repository software and associated documentation are covered by the [MIT License](../LICENSE.txt), subject to any separately identified third-party components. HookTheory/SheetSage annotations, source melodies and derived musical materials are not automatically covered by that license. The exact archive version and redistribution permissions remain unverified; see [DATASETS.md](../DATASETS.md). Do not redistribute the source dataset or experimental backups without appropriate authorization. Existing tracked audio and public deployment should also be reviewed against the applicable rights.

Participant-level responses, timestamps, identifiers and optional demographic information require appropriate privacy safeguards. Publish aggregate results and only appropriately reviewed, authorized research data.

## Acknowledgments

The study uses musical annotations originating from HookTheory and distributed through SheetSage. It builds on the HARMONIX and Explainable Melody Harmonizer research projects. Generative AI assisted manuscript editing and graphics preparation, as disclosed in the conference manuscript.
