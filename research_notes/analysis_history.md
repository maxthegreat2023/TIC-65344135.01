# Research and Analysis History

**Project:** TIC 65344135.01  
**Investigation record started:** 2026-12-03  
**Status:** Ongoing

This document records the development of the independent investigation, including analysis methods, important results, changes in interpretation, and unresolved questions.

## 2026-12-03 — Independent investigation summary

### Research objective

Independently investigate the TESS transit candidate TIC 65344135.01, with particular attention to:

- Whether the recurring signal is consistent with a planetary transit.
- Whether TIC 65344135 or its nearby companion TIC 65344134 is the source.
- Whether aperture contamination affects the inferred transit depth.
- Whether an eclipsing binary or another astrophysical explanation can account for the observations.
- How reliably the available data constrain the planet's radius.

### Observations examined

The investigation has focused on TESS observations from:

- Sector 97
- Sector 106
- Sector 108

The working period is approximately 36.878316 days.

### Host-star localization

The two nearby stars are separated by approximately 5.9 arcseconds.

Independent centroid and PRF-based investigations have generally favored TIC 65344135 as the signal source. However, the small separation produces substantial degeneracy in the PRF fits.

**Current interpretation:** TIC 65344135 is the leading host-star candidate, but the identification remains provisional.

### Transit modeling

The investigation included:

- Individual event fitting.
- Joint fitting of Sectors 106 and 108.
- BATMAN transit modeling.
- Finite-exposure integration.
- Limb-darkening sensitivity tests.
- Baseline and fitting-window sensitivity tests.
- SAP modeling with explicit dilution.
- PDCSAP modeling.
- Block-bootstrap uncertainty estimation.

The joint dilution-aware SAP and PDCSAP fits produced similar provisional radius estimates.

### Provisional radius

The current working estimate is approximately 7.4 Earth radii, conditional on TIC 65344135 being the host star.

The 20-cadence block-bootstrap result using the Gaia GSP-Phot stellar radius gave an approximate 95% interval of 7.0–7.9 Earth radii.

This interval does not include every possible systematic uncertainty, especially uncertainty in the host star and the possibility of an incorrect astrophysical model.

### Other derived properties

Using the provisional radius and stellar parameters, the investigation has explored:

- A mass estimate from an empirical mass-radius relation.
- Approximate bulk density.
- Surface gravity.
- Orbital semi-major axis.
- Incident stellar flux.
- Illustrative equilibrium temperature.

The mass is predicted, not measured. These derived quantities are therefore conditional estimates.

### Remaining questions

1. Can the host star be identified conclusively?
2. Can the eclipsing-binary alternative be excluded?
3. How much additional uncertainty comes from the transit model and stellar parameters?
4. Can resolved ground-based photometry provide independent localization?
5. Can radial-velocity measurements constrain the candidate's mass?

### Scientific status

The signal remains a credible but unconfirmed planet candidate.

No claim of planetary confirmation or validation is made.

---

## Future entries

New entries should be added chronologically, including:

- Date of analysis.
- Data or sectors examined.
- Script names and versions.
- Methods used.
- Numerical results.
- Uncertainties and limitations.
- Changes to previous conclusions.

Earlier results should not be silently overwritten. If an analysis changes, preserve the earlier result and explain why the interpretation changed.
