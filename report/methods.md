# Methods: Independent Analysis of TIC 65344135.01

## 1. Scope

This document describes the methods used in the independent investigation
of TESS candidate TIC 65344135.01. The analysis is ongoing. The candidate
has not been confirmed as a planet, and the identity of the transit host
is not considered conclusively established.

The original candidate identification is attributed to Jhon Marlon
Basayo Del Castillo. This repository documents a separate, independent
analysis.

## 2. Photometric data

The joint transit analyses use TESS light-curve FITS files stored locally
under:

`~/TIC65344134_INVESTIGATION/NEIGHBOR_LC`

The current joint fits use observations from Sectors 106 and 108.
The scripts select finite measurements with QUALITY = 0 and normalize
the selected flux measurements by their median.

The current two-event fit is not a complete reanalysis of every reported
transit. Results should therefore be interpreted as conditional on the
selected observations.

## 3. Joint transit modeling

The primary transit model is implemented with the BATMAN package.

The joint fit uses:
- Orbital period: 36.878316 days
- Scaled semimajor axis: a/R* = 46.738
- TESS exposure time: 30 minutes
- Supersampling factor: 15
- Circular orbit
- Quadratic limb darkening
- Adopted limb-darkening coefficients: u1 = 0.35, u2 = 0.20

The planet-to-star radius ratio and impact parameter are shared between
the two events. Each sector has its own baseline, local slope, and timing
shift.

The fit uses robust least-squares optimization. The resulting radius
estimate depends on the adopted host star and fixed orbital assumptions.

## 4. Bootstrap uncertainty analysis

The bootstrap script resamples residuals in blocks rather than treating
individual cadences as independent. This is intended to preserve some
short-timescale correlated structure in the residuals.

The current implementation uses:
- 300 bootstrap trials
- Block lengths of 10 and 20 cadences
- A fixed random seed for reproducibility

The resulting intervals describe uncertainty under this particular
model and resampling procedure. They do not include every possible
systematic uncertainty, host-star ambiguity, or model misspecification.

## 5. Limb-darkening sensitivity

The limb-darkening sensitivity script repeats the fit using alternative
quadratic limb-darkening coefficient pairs:
- (0.35, 0.20)
- (0.25, 0.25)
- (0.45, 0.15)

This tests how sensitive the fitted transit parameters are to the
adopted stellar limb-darkening prescription.

## 6. SAP dilution analysis

A separate analysis uses SAP flux and the CROWDSAP value recorded in
the light-curve FITS header.

The diluted model is:

F_SAP(t) = [B + S(t)] [1 - C(1 - F_transit(t))]

where B is the local baseline, S(t) represents the local linear trend,
C is the adopted crowding fraction, and F_transit(t) is the normalized
transit model.

CROWDSAP is treated as an input from the data product, not as a
freely measured source-separation solution. Uncertainty in contamination
and source localization remains a limitation.

## 7. Gaia stellar characterization

The Gaia query script retrieves stellar information for the two nearby
candidate sources:

- TIC 65344134: Gaia DR3 source 5070615819605296896
- TIC 65344135: Gaia DR3 source 5070615819605297024

The query includes available temperature, surface gravity, metallicity,
distance, extinction, mass, radius, luminosity, age, and quality fields.

Catalog parameters are model-dependent estimates and should not be
treated as direct measurements without considering their uncertainties
and quality flags.

## 8. Current interpretation and limitations

The current independent fits produce a provisional planet-radius
estimate near 7.4 Earth radii under the assumption that TIC 65344135
is the host star. The bootstrap results are conditional on the
adopted model and selected events.

The nearby source TIC 65344134 remains relevant to the source-localization
problem. The current analysis does not conclusively eliminate an
eclipsing-binary explanation or establish the host star beyond doubt.

The candidate must therefore remain classified as unconfirmed.

## 9. Reproducibility

The scripts are provided in the `scripts/` directory. They expect the
local data directory described above and the relevant Python packages,
including NumPy, Astropy, SciPy, Astroquery, and BATMAN.

The scripts do not include the underlying TESS data files. Paths,
catalog values, software versions, and data-product versions should be
recorded when preparing a fully reproducible release.
