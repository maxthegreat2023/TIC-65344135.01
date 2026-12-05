# Independent Research Contributions

## Project

**TESS candidate:** TIC 65344135.01  
**Primary target:** TIC 65344135  
**Nearby comparison source:** TIC 65344134

## 1. Attribution and scope

The original identification and reporting of TIC 65344135.01 are credited to
Jhon Marlon Basayo Del Castillo (`basayodelcastillo`).

This repository documents a separate, independent investigation of the
candidate. Its purpose is to independently examine the available photometric,
astrometric, and pixel-level evidence, test the reliability of previously
reported measurements, and investigate alternative explanations for the
observed signal.

This work does not claim the original candidate discovery.

## 2. Independently conducted analyses

The following analyses were developed and conducted for this investigation:

### Photometric analysis
- Independently examined available TESS light-curve data.
- Analyzed individual transit-like events rather than relying exclusively
  on a combined light curve.
- Refit individual event shapes and measured their depths, durations,
  timing, and residual scatter.
- Compared SAP and PDCSAP photometry to investigate the sensitivity of
  measured depths to photometric processing.
- Examined the consistency of event measurements across observing sectors.

### Ephemeris and timing analysis
- Independently refitted event centers.
- Compared measured event times with the proposed linear ephemeris.
- Examined timing residuals across the analyzed events.

### Nearby-source and host-attribution analysis
- Investigated the nearby Gaia sources TIC 65344135 and TIC 65344134.
- Compared their astrometric and stellar-characterization information.
- Examined local pixel centroids and difference-image measurements.
- Conducted PRF-based comparisons of the two possible source locations.
- Tested whether source-attribution preferences remained consistent
  across individual events and bootstrap realizations.

### Stellar and catalog cross-checks
- Examined Gaia stellar parameters and radius estimates for both nearby
  sources.
- Reviewed available Gaia radial-velocity catalog measurements.
- Distinguished catalog-level information from dedicated radial-velocity
  follow-up capable of testing the candidate's orbital interpretation.

## 3. Important independent findings

The current investigation identifies several important qualifications:

1. A recurring transit-like signal is present at an approximately
   36.878316-day period in the four individually analyzed events.
2. The measured event depths depend on the photometric product and
   extraction assumptions. SAP and PDCSAP measurements are not
   interchangeable.
3. Pixel-level and PRF-based analyses do not consistently identify one
   source as the host of every event.
4. Different events show different PRF model preferences. This prevents
   a confident assignment of the signal to either nearby Gaia source.
5. The available Gaia catalog radial velocities do not constitute a
   dedicated search for a companion at the candidate's proposed period.

These findings are documented with the underlying measurements, figures,
tables, and analysis methods elsewhere in this repository.

## 4. Current scientific interpretation

The most defensible current interpretation is:

**TIC 65344135.01 is a recurring transit-like signal with unresolved
host attribution.**

The investigation does not currently establish that the signal is caused
by a planet orbiting TIC 65344135 or TIC 65344134.

An eclipsing-binary or other astrophysical alternative has not been
conclusively excluded. A definitive planetary radius is therefore not
adopted.

This distinction is important: a transit-like signal, a secure host-star
identification, and confirmation of a planet are separate scientific
questions.

## 5. Reproducibility and research record

The repository preserves the independent analysis through:

- Python analysis scripts.
- Individual-event measurements and fit results.
- Ephemeris and timing measurements.
- SAP and PDCSAP comparison tables.
- Pixel-centroid and PRF comparison results.
- Gaia stellar and radial-velocity catalog tables.
- Diagnostic figures.
- Methods and results documentation.
- Git commit history.

The intention is to make the analysis inspectable and reproducible, and
to distinguish measured results from assumptions and interpretations.

## 6. Remaining work

Further work is needed before a stronger planetary interpretation is
justified. Important next steps include:

- Auditing the PRF models and their source-position assumptions.
- Testing host-attribution stability under alternative fitting choices.
- Investigating the SAP/PDCSAP depth discrepancy.
- Obtaining additional observations capable of distinguishing the
  nearby sources.
- Testing the eclipsing-binary alternative with appropriate follow-up.

## 7. Research integrity statement

This document records the scope and findings of the independent work
currently represented in this repository. It does not claim that every
analysis is final or that every scientific uncertainty has been resolved.

Original candidate identification is acknowledged separately from the
subsequent independent investigation. Conclusions will be revised if
additional evidence changes the interpretation.
