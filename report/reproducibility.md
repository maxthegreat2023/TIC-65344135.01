# Reproducibility Guide

## 1. Purpose and scope

This document describes the computational environment, input-data
requirements, available analysis scripts, and limitations relevant to
reproducing the independent investigation of TESS candidate
TIC 65344135.01.

The repository preserves analysis code, selected results tables,
diagnostic figures, and scientific documentation.

Not every intermediate analysis script or original data product is
currently included. This is a partial reproducibility package rather
than a complete one-command reproduction of every result.

The candidate remains unconfirmed, and its host star remains unresolved.

## 2. Tested computational environment

The environment used for the current analysis was:

| Component | Tested version |
|---|---|
| Python | 3.13.5 |
| NumPy | 2.5.4 |
| SciPy | 1.18.1 |
| pandas | 2.3.3 |
| Matplotlib | 3.11.2 |
| Astropy | 8.0.3 |
| Astroquery | 0.4.11 |
| Lightkurve | 2.6.0 |
| batman-package | 2.5.3 |
| emcee | 3.1.6 |
| scikit-learn | 1.9.1 |

Operating environment:

- Linux x86_64
- glibc 2.41
- Python virtual environment

These versions describe the tested environment. They do not guarantee
identical behavior on every future Python installation.

## 3. Environment setup

The tested package versions are recorded in the repository's
`requirements.txt` file.

Create and activate a virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip

Install the pinned dependencies:

    python -m pip install -r requirements.txt

The tested Python version was 3.13.5. Using the same Python version
and pinned package versions is recommended when reproducing the
analysis.

To preserve a snapshot of the complete installed environment,
including additional packages:

    python -m pip freeze > environment_snapshot.txt

The requirements file records the principal tested dependencies.
It does not guarantee identical results across different operating
systems, data versions, or numerical-library configurations.

## 4. Input data requirements

The transit-fitting scripts require local TESS light-curve FITS files.

The joint transit scripts expect files under:

~/TIC65344134_INVESTIGATION/NEIGHBOR_LC

The scripts search for Sector 106 and Sector 108 files matching:

- *s0106*65344135*_lc.fits
- *s0108*65344135*_lc.fits

Relevant FITS light-curve columns include:

- TIME
- PDCSAP_FLUX
- SAP_FLUX
- QUALITY

The joint fitting analysis selects finite time and flux measurements
with QUALITY = 0, then analyzes windows around the relevant events.

The event centers used by the published joint-fitting script are:

| Sector | Event center (BTJD) |
|---|---:|
| 106 | 4241.735471 |
| 108 | 4315.492237 |

The Gaia DR3 catalog analysis requires an internet connection to query
Gaia archive services.

Original TESS FITS files are not included in this repository. Users
must obtain the appropriate data independently and preserve their
provenance when reproducing the analysis.

## 5. Published analysis scripts

The repository currently contains the following principal scripts:

| Script | Purpose |
|---|---|
| `tic65344134_65344135_gaia_stellar.py` | Retrieves Gaia DR3 stellar parameters for the nearby sources |
| `tic65344135_joint_batman.py` | Performs a joint BATMAN transit fit to Sector 106 and Sector 108 events |
| `tic65344135_joint_bootstrap.py` | Tests parameter stability using block bootstrap resampling |
| `tic65344135_joint_limb_sensitivity.py` | Tests sensitivity to adopted limb-darkening coefficients |
| `tic65344135_joint_sap_dilution.py` | Examines SAP photometry with a CROWDSAP-based dilution correction |

These scripts represent a subset of the analyses documented in the
repository. Some diagnostic tables and figures were produced by
additional scripts that are not currently included.

## 6. Suggested execution order

1. Obtain the required TESS light-curve FITS files and place them in
   the expected local data directory.
2. Verify that the files contain the required time, flux, and quality
   columns.
3. Run the joint transit-fitting script.
4. Run the bootstrap analysis.
5. Run the limb-darkening sensitivity analysis.
6. Run the SAP dilution analysis.
7. Run the Gaia stellar-parameter script separately, with internet
   access available.

The Gaia script queries external catalog services. Its results can
change if the underlying catalog or query services are updated.

The joint-fitting scripts should be checked against their input paths
and the installed dependencies before execution.

## 7. Published results and figures

Selected result tables are stored in:

`results/tables/`

Diagnostic figures are stored in:

`figures/`

The results include event measurements, fitted transit parameters,
SAP and PDCSAP depth comparisons, local centroid measurements,
PRF hypothesis comparisons, bootstrap results, and Gaia stellar
characterization.

Not every published table or figure can currently be regenerated
using only the scripts included in this repository.

## 8. Validation and comparison

A reproduction attempt should compare its outputs with the published
results rather than relying only on whether a script completes.

Useful comparison quantities include:

- Event centers and timing residuals
- Transit depths and durations
- Fit residual scatter
- Fitted radius ratio and impact parameter
- Bootstrap parameter distributions
- Sensitivity to limb-darkening assumptions
- Differences between SAP and PDCSAP measurements

Small numerical differences may arise from software versions,
input-data revisions, quality filtering, and optimization behavior.

## 9. Scientific limitations

Several limitations affect interpretation:

- The published joint BATMAN fit analyzes the Sector 106 and Sector
  108 events, not all four events in the broader event analysis.
- Two nearby Gaia sources are separated by approximately six
  arcseconds, complicating attribution of the transit-like signal.
- Pixel-level and PRF comparisons do not consistently identify one
  host source across all analyzed events.
- SAP and PDCSAP transit depths differ, so dilution and photometric
  extraction effects remain important.
- The CROWDSAP-based calculation is a diagnostic correction, not a
  complete pixel-level deblending solution.
- Gaia catalog radial velocities are not a dedicated radial-velocity
  search at the candidate's orbital period.
- An eclipsing-binary explanation has not been ruled out.
- No definitive planetary radius is reported because host attribution
  and dilution remain unresolved.

The appropriate current interpretation is a recurring transit-like
signal with unresolved host attribution. The candidate is not
confirmed as a planet.

## 10. Future reproducibility improvements

Future versions of this repository should aim to include:

- A complete dependency lock or environment snapshot
- All scripts needed to regenerate published diagnostic tables
- Data acquisition instructions and exact data-product identifiers
- A documented end-to-end execution workflow
- Automated checks comparing regenerated outputs with reference
  results
- Versioned releases of the analysis package

These additions would make the investigation easier to audit and
independently reproduce.
