# Methods: TIC 65344135.01 Independent Investigation

## 1. Joint transit modeling

The primary joint transit model is implemented in:

`scripts/tic65344135_joint_batman.py`

It fits two observed transit events simultaneously:

| TESS sector | Event center (BTJD) |
|---|---:|
| 106 | 4241.735471 |
| 108 | 4315.492237 |

The model uses:

- BATMAN transit modeling.
- A shared planet-to-star radius ratio.
- A shared impact parameter.
- A fixed scaled semi-major axis of 46.738.
- A fixed orbital period of 36.878316 days.
- A circular orbit.
- Quadratic limb darkening, with coefficients 0.35 and 0.20.
- 30-minute exposure integration using 15 subsamples.
- Separate baseline, slope, and timing adjustment for each event.

A robust least-squares loss (`soft_l1`) is used.

The resulting radius estimate depends on the adopted stellar radius of 0.9583 solar radii.

## 2. Block-bootstrap uncertainty analysis

Implemented in:

`scripts/tic65344135_joint_bootstrap.py`

The bootstrap uses residual block resampling to preserve some time-correlated noise rather than treating every cadence as independent.

Two block lengths are tested:

- 10 cadences.
- 20 cadences.

There are 300 bootstrap trials per block length.

The analysis estimates the distribution of fitted radius and impact parameter under the adopted transit model and residual-resampling procedure.

**Limitation:** These intervals are conditional on the selected events, model assumptions, stellar radius, scaled semi-major axis, and residual-bootstrap method. They do not account for every possible systematic uncertainty or the possibility that the signal is not planetary.

## 3. Limb-darkening sensitivity

Implemented in:

`scripts/tic65344135_joint_limb_sensitivity.py`

Three quadratic limb-darkening coefficient pairs are compared:

| Case | u1 | u2 |
|---|---:|---:|
| Original | 0.35 | 0.20 |
| Alternative | 0.25 | 0.25 |
| Stronger linear | 0.45 | 0.15 |

The joint fit is repeated for each pair to evaluate how the fitted radius and impact parameter respond to changes in the assumed stellar intensity profile.

This is a sensitivity test, not a complete uncertainty analysis of stellar limb darkening.

## 4. SAP modeling with explicit dilution

Implemented in:

`scripts/tic65344135_joint_sap_dilution.py`

This analysis fits the SAP light curves while explicitly incorporating the SPOC CROWDSAP fraction.

The modeled flux is:

\[
F_{\mathrm{SAP}}(t)
=
(B+St)\left[1-C(1-F_{\mathrm{transit}}(t))\right]
\]

where:

- \(B\) is the local baseline.
- \(S\) is the baseline slope.
- \(C\) is the CROWDSAP fraction.
- \(F_{\mathrm{transit}}\) is the undiluted transit model.

This provides an independent cross-check against the PDCSAP analysis.

CROWDSAP is treated as a fixed input from the FITS header. Its uncertainty is not directly measured by this script.

## 5. Gaia stellar parameters

Implemented in:

`scripts/tic65344134_65344135_gaia_stellar.py`

This script queries Gaia DR3 astrophysical parameters for both nearby stars:

- TIC 65344134: Gaia DR3 source 5070615819605296896.
- TIC 65344135: Gaia DR3 source 5070615819605297024.

The query retrieves stellar temperature, surface gravity, metallicity, distance, extinction, mass, radius, luminosity, age, and FLAME flags.

These parameters inform the transit-radius conversion and the comparison of the two possible host stars.

Gaia-derived stellar properties are model-dependent and should not be interpreted as direct measurements without qualification.

## 6. Data requirements

The transit-fitting scripts currently expect TESS light-curve FITS files under:

`~/TIC65344134_INVESTIGATION/NEIGHBOR_LC`

They search for files matching the relevant sector and TIC identifier.

The scripts require Python packages including:

- NumPy
- Astropy
- SciPy
- BATMAN

The Gaia query script additionally requires Astroquery.

## 7. Reproducibility and limitations

The current scripts represent the analysis as implemented during this investigation.

For reproducibility, future releases should also record:

- Exact FITS filenames and archive identifiers.
- Package versions.
- Script execution dates.
- Full terminal output.
- Generated tables and figures.
- Any changes to model assumptions.

The current joint fit is based on two events. Its statistical uncertainty should not be confused with the full uncertainty in the candidate's physical interpretation.

The analysis does not establish planetary confirmation, exclude all eclipsing-binary scenarios, or conclusively identify the host star.
