# Independent Investigation of TESS Candidate TIC 65344135.01

**Candidate:** TIC 65344135.01
**Primary target:** TIC 65344135
**Nearby source:** TIC 65344134
**Research status:** Ongoing independent investigation
**Candidate status:** Unconfirmed

## 1. Overview

This repository documents an independent investigation of the TESS
transit-like signal associated with candidate TIC 65344135.01.

The work examines event recurrence, transit fitting, photometric extraction,
dilution, pixel-level localization, nearby Gaia sources, and alternative
astrophysical explanations.

The central unresolved question is whether the signal originates from
TIC 65344135, its nearby source TIC 65344134, or another explanation.

## 2. Attribution and prior work

The original identification and initial candidate analysis were performed
by **Jhon Marlon Basayo Del Castillo** (`basayodelcastillo`).

This repository documents a separate, independent investigation. It does
not claim discovery of the original candidate. The purpose is to preserve
additional analysis, independently evaluate the evidence, and document
both supporting results and unresolved questions.

## 3. Working ephemeris

| Parameter | Value |
|---|---:|
| Period | 36.878316 days |
| Reported period uncertainty | ±0.000102 days |
| Reported epoch | BJD_TDB 2461315.49149 |
| Reported epoch uncertainty | ±0.00248 days |

Four events were independently analyzed in detail in Sectors 97, 106,
and 108. Their fitted centers are consistent with the working linear
ephemeris to within approximately 2.4 minutes.

## 4. Current scientific assessment

The available evidence supports a recurring transit-like signal, but
does not yet establish its host star or planetary nature.

Important findings include:

- Four independently fitted events recur near the predicted times.
- SAP and PDCSAP measurements produce materially different transit depths.
- Pixel-centroid measurements place the flux deficit near the target region.
- PRF comparisons favor different nearby sources for different events.
- The PRF templates are highly correlated, complicating source discrimination.
- Gaia radial-velocity catalog measurements do not resolve the candidate's
  nature or establish an eclipsing-binary alternative.

**Current conclusion:** The host star remains unresolved. The candidate
has not been confirmed as a planet, and an eclipsing-binary explanation
has not been ruled out.

A definitive planet radius is not adopted because it depends on resolving
the host-star and dilution questions.

See the [detailed results](report/results.md) for measurements, tables,
and qualifications.

## 5. Methods and analysis

The investigation has included:

- Individual event measurements and transit fits.
- Linear ephemeris and event-timing checks.
- SAP and PDCSAP comparisons.
- Aperture contamination and dilution tests.
- Pixel-level difference and centroid measurements.
- PRF-based source-hypothesis comparisons.
- Two-source fitting and block-bootstrap analysis.
- Limb-darkening and transit-model sensitivity tests.
- Gaia stellar-parameter and spectroscopy checks.

Method descriptions are available in [report/methods.md](report/methods.md).

## 6. Repository contents

```text
TIC-65344135.01/
├── README.md
├── CITATION.cff
├── report/
│   ├── methods.md
│   └── results.md
├── scripts/
├── results/
│   └── tables/
├── figures/
└── research_notes/
    └── analysis_history.md
```

The results tables preserve event measurements, timing fits, Gaia parameters,
centroid measurements, and PRF comparisons. Diagnostic figures are organized
by analysis topic.

## 7. Reproducibility and data

The project aims to preserve analysis scripts, source identifiers,
measurements, uncertainty calculations, diagnostic plots, and changes in scientific interpretation.

Large original TESS data products are generally not stored in this repository. Their archive identifiers and retrieval procedures should be documented alongside the relevant analysis.

## 8. Future work

Priority investigations include:

1. Testing PRF localization under alternative background and registration assumptions.
2. Reconciling SAP and PDCSAP depth differences.
3. Improving separation of the two nearby sources.
4. Testing the eclipsing-binary alternative.
5. Seeking independent observations capable of resolving the host.
6. Revisiting planetary parameters only after host attribution is better constrained.

---

**Research principle:** Evaluate the planetary interpretation against alternative explanations, preserve uncertainty, and report conclusions only as strongly as the evidence permits.
