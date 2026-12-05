# Independent Investigation of TESS Candidate TIC 65344135.01

**Research focus:** Transit analysis, host-star identification, and characterization of a possible exoplanet  
**Target:** TIC 65344135  
**Nearby companion:** TIC 65344134  
**Research status:** Ongoing independent investigation  
**Candidate status:** Unconfirmed

---

## 1. Project Overview

This repository documents an independent investigation of the possible transiting planet candidate TIC 65344135.01 using publicly available Transiting Exoplanet Survey Satellite (TESS) observations.

The investigation examines the transit signal, its consistency across observing sectors, the identity of the possible host star, aperture contamination, pixel-level localization, transit-model sensitivity, and the candidate's possible physical properties.

A major part of this work is distinguishing a genuine planetary transit from alternative explanations, particularly an eclipsing binary or a signal originating from the nearby companion star TIC 65344134.

The goal is to produce a transparent, reproducible scientific record, including analysis scripts, measurements, uncertainty estimates, diagnostic plots, and the limitations of the results.

## 2. Attribution and Relationship to Prior Work

The original identification and initial candidate analysis were performed by **Jhon Marlon Basayo Del Castillo** (`basayodelcastillo`), who reported TIC 65344135.01 as a community planet candidate.

This repository documents a separate, independent investigation of the candidate.

The original identification and the subsequent independent analysis are distinct contributions. This project does not claim to have discovered the candidate. It aims to document additional analysis and independently evaluate the evidence.

Prior work will be acknowledged wherever relevant.

## 3. Candidate Ephemeris

The working orbital period reported for the candidate is:

| Parameter | Value |
|---|---:|
| Orbital period | 36.878316 days |
| Period uncertainty | ±0.000102 days |
| Reported transit epoch | BJD_TDB 2461315.49149 |
| Epoch uncertainty | ±0.00248 days |

The independent analysis has examined events in TESS Sectors 97, 106, and 108, among other available observations.

The candidate's periodicity is an important part of the evidence, but periodicity alone does not establish a planetary origin.

## 4. Host-Star Investigation

A major complication is the presence of two nearby stars:

- TIC 65344134
- TIC 65344135

Their angular separation is approximately 5.9 arcseconds.

The investigation has compared their stellar parameters, photometry, aperture contamination, pixel-level signal localization, and transit fits.

Several independent analyses favor TIC 65344135 as the source of the transit signal. However, the close separation makes the localization difficult, and the host-star identification is not considered definitive.

Resolved follow-up photometry would be valuable for determining which star produces the signal.

## 5. Independent Transit Analysis

The independent investigation has included:

- Individual transit-event measurements.
- Comparisons between observing sectors.
- SAP and PDCSAP light-curve analysis.
- Explicit aperture-dilution modeling.
- Pixel-level and PRF-based localization tests.
- Joint transit fitting across multiple events.
- Finite-exposure integration.
- Limb-darkening sensitivity analysis.
- Window-size sensitivity tests.
- Block-bootstrap uncertainty estimation.

The analysis has also examined whether the observed events show convincing secondary eclipses or odd-even depth differences.

No convincing secondary eclipse or odd-even difference has been established so far. This does not eliminate the eclipsing-binary possibility.

## 6. Provisional Planetary Parameters

The following values represent the current working interpretation, conditional on TIC 65344135 being the host star.

| Parameter | Working estimate |
|---|---:|
| Planet radius | ~7.4 Earth radii |
| Approximate radius interval | 7.0–7.9 Earth radii |
| Planet mass | ~43 Earth masses |
| Mean density | ~0.58 g/cm³ |
| Surface gravity | ~7.7 m/s² |
| Semi-major axis | ~0.208 AU |
| Incident stellar flux | ~17.7 Earth fluxes |
| Equilibrium temperature | ~522 K |

**Important qualifications:**

- The radius is a provisional transit-model result, not a direct measurement.
- The approximate radius interval comes from block-bootstrap analysis and does not include every possible systematic uncertainty.
- The radius assumes TIC 65344135 is the host star.
- The mass is predicted using a mass-radius relation; it has not been measured through radial velocities.
- Density and surface gravity depend on the predicted mass and fitted radius.
- Equilibrium temperature depends on assumptions about albedo and heat redistribution.

These estimates should not be interpreted as confirmation or validation of the candidate.

## 7. Current Scientific Assessment

The signal is a credible planet candidate, but several important questions remain unresolved.

### Evidence supporting the candidate

- A recurring transit-like signal is present.
- The reported period is consistent with the observed event timing.
- Independent analyses favor TIC 65344135 as the likely host.
- Joint transit fits produce a consistent provisional radius.
- Dilution-aware SAP modeling and PDCSAP modeling produce similar joint radius estimates.

### Remaining uncertainties

- The nearby companion complicates host-star identification.
- The PRF fits are highly correlated because the stars are closely separated.
- An eclipsing-binary explanation has not been excluded.
- The transit depths and shapes show substantial scatter and residual variability.
- The planetary mass is predicted rather than measured.
- Additional resolved observations are needed.

**Current conclusion:** TIC 65344135.01 remains an unconfirmed planet candidate. The available analysis is encouraging, but it is not sufficient to establish that the object is a planet.

## 8. Repository Organization

The planned repository structure is:

```text
TIC-65344135.01/
│
├── README.md
├── CITATION.cff
│
├── report/
│   └── scientific_report.md
│
├── scripts/
│   └── analysis scripts
│
├── results/
│   └── measurements and result tables
│
├── figures/
│   └── diagnostic plots
│
└── research_notes/
    └── dated analysis history
```

Files will be added as the analysis is organized and checked for reproducibility.

## 9. Reproducibility

The project aims to preserve:

- Analysis scripts.
- Data-source information.
- TESS sector identifiers.
- Relevant FITS file metadata.
- Stellar parameter sources.
- Transit-fit outputs.
- Uncertainty calculations.
- Diagnostic figures.
- Scientific decisions and changes in interpretation.

Large original TESS data products will generally not be stored in this repository. Their archive identifiers and retrieval procedures should instead be documented.

## 10. Future Work

Potential next steps include:

1. Further examination of the host-star localization.
2. Additional tests of the eclipsing-binary alternative.
3. Organization and publication of the independent analysis scripts.
4. Preparation of a complete scientific report.
5. Resolved follow-up photometry.
6. Radial-velocity observations, if feasible.
7. Continued refinement of the candidate's physical parameters.

---

**Research principle:** The purpose of this investigation is not to assume that the signal is a planet, but to test that interpretation against the available evidence and document both the strengths and limitations of the analysis.
