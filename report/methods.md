# Methods: Independent Investigation of TIC 65344135.01

## 1. Scope and attribution

This document describes the methods used in the independent investigation
of TESS candidate TIC 65344135.01.

The original candidate identification is attributed to Jhon Marlon
Basayo Del Castillo. This repository documents a separate, independent
analysis and does not claim the original candidate discovery.

The candidate has not been confirmed as a planet. The identity of the
transit host is not considered conclusively established.

## 2. Photometric data

The joint transit analyses use TESS light-curve FITS files stored locally
under:

`~/TIC65344134_INVESTIGATION/NEIGHBOR_LC`

The current joint fits use observations from Sectors 106 and 108.

The fitted event centers are:

| TESS sector | Event center (BTJD) |
|---|---:|
| 106 | 4241.735471 |
| 108 | 4315.492237 |

The scripts select finite measurements with QUALITY = 0 and normalize
the selected flux measurements by their median.

The current two-event fit is not a complete reanalysis of every reported
transit. Results should therefore be interpreted as conditional on the
selected observations.

## 3. Joint transit modeling

The primary transit model is implemented in:

`scripts/tic65344135_joint_batman.py`

The model uses the BATMAN transit-modeling package and fits the two
observed events simultaneously.

Adopted parameters and assumptions:

- Orbital period: 36.878316 days
- Scaled semimajor axis: a/R* = 46.738
- Circular orbit
- Quadratic limb darkening
- Limb-darkening coefficients: u1 = 0.35, u2 = 0.20
- TESS exposure time: 30 minutes
- Supersampling factor: 15

The planet-to-star radius ratio and impact parameter are shared between
the two events. Each sector has its own baseline, local slope, and timing
adjustment.

The fit uses robust least-squares optimization with a soft_l1 loss.

The resulting planet-radius estimate depends on the adopted stellar
radius, host-star assumption, fixed orbital parameters, and transit
model assumptions.

## 4. Block-bootstrap uncertainty analysis

Implemented in:

`scripts/tic65344135_joint_bootstrap.py`

The bootstrap resamples residuals in blocks rather than treating
individual cadences as independent. This is intended to preserve some
short-timescale correlated structure in the residuals.

The current implementation uses:

- 300 bootstrap trials per block length
- Block lengths of 10 and 20 cadences
- A fixed random seed for reproducibility

The analysis estimates distributions of fitted radius and impact
parameter under the adopted transit model and residual-resampling
procedure.

These intervals are conditional on the selected events, model
assumptions, stellar parameters, and resampling method. They do not
account for every possible systematic uncertainty, host-star ambiguity,
or model misspecification.

## 5. Limb-darkening sensitivity

Implemented in:

`scripts/tic65344135_joint_limb_sensitivity.py`

Three quadratic limb-darkening coefficient pairs are compared:

| Case | u1 | u2 |
|---|---:|---:|
| Adopted | 0.35 | 0.20 |
| Alternative | 0.25 | 0.25 |
| Alternative | 0.45 | 0.15 |

The joint fit is repeated for each pair to evaluate how the fitted
radius and impact parameter respond to changes in the assumed stellar
intensity profile.

This is a sensitivity test, not a complete uncertainty analysis of
stellar limb darkening.

## 6. SAP modeling with explicit dilution

Implemented in:

`scripts/tic65344135_joint_sap_dilution.py`

A separate analysis uses SAP flux and the CROWDSAP fraction recorded
in the light-curve FITS header.

The diluted model is:

\[
F_{\mathrm{SAP}}(t)
=
(B+St)\left[1-C(1-F_{\mathrm{transit}}(t))\right]
\]

where:

- B is the local baseline.
- S is the local baseline slope.
- C is the adopted CROWDSAP fraction.
- F_transit is the normalized transit model.

This provides an independent cross-check against the PDCSAP analysis.

CROWDSAP is treated as a fixed input from the data product. Its
uncertainty is not directly measured by this script, and it does not
independently resolve the source-localization problem.

## 7. Gaia stellar characterization

Implemented in:

`scripts/tic65344134_65344135_gaia_stellar.py`

The Gaia query script retrieves stellar information for two nearby
candidate sources:

- TIC 65344134: Gaia DR3 source 5070615819605296896
- TIC 65344135: Gaia DR3 source 5070615819605297024

The query includes available temperature, surface gravity, metallicity,
distance, extinction, mass, radius, luminosity, age, and quality fields.

These catalog parameters inform the comparison of possible host stars
and the conversion from planet-to-star radius ratio to planet radius.

Gaia-derived stellar properties are model-dependent estimates and
should not be interpreted as direct measurements without considering
their uncertainties and quality flags.

## 8. Current interpretation and limitations

The current independent fits produce a provisional planet-radius
estimate near 7.4 Earth radii under the assumption that TIC 65344135
is the host star.

The bootstrap results are conditional on the adopted model and selected
events. They do not include all possible systematic uncertainties.

The nearby source TIC 65344134 remains relevant to the source-localization
problem. The current analysis does not conclusively establish the host
star or eliminate an eclipsing-binary explanation.

The candidate must therefore remain classified as unconfirmed.

## 9. Reproducibility and data requirements

The scripts are provided in the `scripts/` directory.

The transit-fitting scripts expect TESS light-curve FITS files under:

`~/TIC65344134_INVESTIGATION/NEIGHBOR_LC`

The scripts require Python packages including:

- NumPy
- Astropy
- SciPy
- BATMAN
- Astroquery (for the Gaia query script)

The scripts do not include the underlying TESS data files.

For a more complete reproducibility record, future releases should
also record:

- Exact FITS filenames and archive identifiers.
- Package and Python versions.
- Script execution dates.
- Full terminal output.
- Generated tables and figures.
- Any changes to model assumptions.

The current joint fit is based on two events. Its statistical
uncertainty should not be confused with the full uncertainty in the
candidate's physical interpretation.

The analysis does not establish planetary confirmation, exclude all
eclipsing-binary scenarios, or conclusively identify the host star.
