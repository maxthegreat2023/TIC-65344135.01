# Results: Independent Analysis of TIC 65344135.01

## 1. Scope and interpretation

This report summarizes the independently reproduced event measurements and
the pixel-level tests currently included in this repository. Four events
were analyzed in detail in the available Sector 97, 106, and 108 light curves.

The results support a recurring transit-like signal. They do not yet establish
which of the two nearby Gaia sources is the host, and they do not establish
that the signal is planetary rather than an eclipsing-binary or other
astrophysical signal.

The numerical results below are conditional on the data products, apertures,
background treatments, and models used in the corresponding analyses.

## 2. Event timing and recurrence

The four independently refitted event centers are:

| Cycle | Sector | Fitted center (BTJD) | Timing residual (minutes) |
|---:|---:|---:|---:|
| 0 | 97 | 3946.708892 | +0.809 |
| 1 | 97 | 3983.586451 | -0.359 |
| 8 | 106 | 4241.733604 | -2.432 |
| 10 | 108 | 4315.493410 | +1.981 |

The residuals are small compared with the event durations. The events are
consistent with the adopted linear ephemeris at the precision of these fits.
The formal timing uncertainties in the table are model-dependent and should
not be interpreted as including every source of systematic uncertainty.

The adopted period used in this investigation is 36.878316 days. This report
describes the four events independently analyzed here; it does not imply that
these are the only events reported in the earlier candidate analysis.

## 3. Individual event fits

Independent fits to the four events returned:

| Sector / cycle | Depth (ppm) | Formal depth error (ppm) | Duration (hours) | Fit RMS (ppm) |
|---|---:|---:|---:|---:|
| S97 / 0 | 5938 | 831 | 4.82 | 5049 |
| S97 / 1 | 7190 | 708 | 5.73 | 5416 |
| S106 / 8 | 7180 | 730 | 5.33 | 5334 |
| S108 / 10 | 6746 | 691 | 5.72 | 5353 |

All four fits converged successfully. However, the fit RMS values are large
relative to the fitted depths. The formal errors describe the fit under its
assumptions and do not account for all correlated noise, detrending choices,
or extraction systematics. The event depths should therefore be treated as
approximate model-dependent measurements rather than high-precision
photometric determinations.

A separate SAP-only event fit returned depths of approximately 2874–3314 ppm,
with fit RMS values of approximately 2244–2475 ppm. These differ from the
independent fit depths above, which were derived using a different light-curve
analysis. The difference is an important photometric-systematics issue and
must not be hidden by selecting only one set of values.

## 4. SAP and PDCSAP depth comparison

The consistent event-depth audit compared SAP_FLUX and PDCSAP_FLUX for both
nearby TIC sources. The measured values were:

| Sector / cycle | TIC | SAP depth (ppm) | PDCSAP depth (ppm) |
|---|---:|---:|---:|
| S97 / 0 | 65344134 | 3185 | 6869 |
| S97 / 0 | 65344135 | 3346 | 5838 |
| S97 / 1 | 65344134 | 2814 | 5637 |
| S97 / 1 | 65344135 | 2720 | 4523 |
| S106 / 8 | 65344134 | 2448 | 5735 |
| S106 / 8 | 65344135 | 2586 | 4719 |
| S108 / 10 | 65344134 | 2131 | 4663 |
| S108 / 10 | 65344135 | 2351 | 4306 |

The two light-curve products produce materially different depths. The
SAP/CROWDSAP diagnostic column is included in the source table, but dividing
by CROWDSAP is not, by itself, a validated two-source deblending procedure.
These values should not be interpreted as definitive intrinsic depths for
either star.

A reliable planet-radius estimate requires a defensible choice of host star
and a consistent treatment of dilution and extraction systematics. A single
radius is therefore not adopted as a final result in this report.

## 5. Nearby Gaia sources

Two nearby Gaia DR3 sources are relevant to the host-identification problem:

| TIC | Gaia DR3 source ID | G magnitude | Effective temperature (K) | Gaia GSP radius (solar radii) |
|---:|---:|---:|---:|---:|
| 65344134 | 5070615819605296896 | 13.055 | 5419 | 0.8733 |
| 65344135 | 5070615819605297024 | 12.800 | 5496 | 0.9583 |

Their angular separation is approximately six arcseconds. Their Gaia RUWE
values are close to 1, but that does not resolve which source produces the
transit-like signal. The Gaia photometric variability flag is reported as
VARIABLE for TIC 65344135 and NOT_AVAILABLE for TIC 65344134. This flag is
not, on its own, evidence that either source is the signal host.

The stellar radii above are Gaia catalog estimates. They are not direct
measurements of the transiting object's radius.

## 6. Pixel-centroid measurements

The local-centroid analysis found offsets from the nominal target position
that depend on aperture and event. Across the tested 4-, 6-, and 8-pixel
apertures, the reported offsets were approximately:

| Sector / cycle | 4-pixel aperture (px) | 6-pixel aperture (px) | 8-pixel aperture (px) |
|---|---:|---:|---:|
| S97 / 0 | 0.410 | 0.400 | 0.272 |
| S97 / 1 | 0.176 | 0.371 | 0.446 |
| S106 / 8 | 0.313 | 0.232 | 0.077 |
| S108 / 10 | 0.116 | 0.236 | 0.204 |

The clean-difference centroid offsets were 0.352, 0.515, 0.462, and
0.701 pixels for the four events, respectively.

These measurements place the observed flux deficit near the target region
on the detector, but the nearby sources are separated by only about six
arcseconds. Sub-pixel centroid offsets alone are not sufficient to assign
the signal to one of them. Aperture dependence, background modeling, PRF
shape, and detector-coordinate uncertainties remain relevant.

## 7. PRF-based host comparison

The single-source PRF hypothesis comparison returned the following
difference in BIC, defined as:

    delta_BIC = BIC(neighbor hypothesis) - BIC(target hypothesis)

| Sector / cycle | PRF correlation | Delta BIC (neighbor - target) | Preferred model in this comparison |
|---|---:|---:|---|
| S97 / 0 | 0.974 | +12.96 | Target |
| S97 / 1 | 0.974 | -47.03 | Neighbor |
| S106 / 8 | 0.964 | -62.55 | Neighbor |
| S108 / 10 | 0.967 | -46.93 | Neighbor |

Positive values favor the target hypothesis under this BIC comparison;
negative values favor the neighbor hypothesis.

The block-bootstrap comparison is consistent with this event dependence:
the target model was favored for the first event, the neighbor model was
strongly favored for the second and third events, and the fourth event was
less decisive. For the fourth event, the bootstrap fraction favoring the
neighbor was approximately 0.77–0.80, while the reported confidence intervals
included zero in the corresponding log-ratio comparisons.

The PRF templates are strongly correlated (approximately 0.964–0.974).
Consequently, even apparently substantial differences in model scores must
be interpreted in the context of the strong similarity between the two
templates and the assumptions of the PRF fitting procedure.

The two-star bootstrap results also show event-dependent fitted amplitudes.
Some fitted amplitudes approach zero boundaries, so these results should
not be treated as direct, model-independent measurements of the fraction
of the signal originating from either star.

Taken together, the current PRF tests do not support a consistent,
unambiguous host assignment across all four events.

## 8. Gaia radial-velocity catalog check

The Gaia DR3 spectroscopy audit contains radial-velocity measurements for
both nearby sources:

| TIC | Mean radial velocity (km/s) | Uncertainty (km/s) | RV transits |
|---:|---:|---:|---:|
| 65344135 | 2.516 | 1.275 | 21 |
| 65344134 | 4.068 | 1.478 | 21 |

Both sources have `non_single_star = 0` in the inspected Gaia table. The
catalog does not provide a robust RV-amplitude measurement for either
source in this audit.

These catalog values are not a dedicated radial-velocity search for the
candidate's orbital period. Their uncertainties and sampling do not allow
this table to rule out an eclipsing-binary interpretation or identify the
transit host. The measurements are retained as catalog context, not as
evidence that the candidate is planetary.

## 9. Current conclusions

The evidence currently supports the following statements:

1. A transit-like flux decrement recurs at times consistent with the adopted
   approximately 36.878316-day ephemeris in the four events analyzed here.
2. The event shapes and depths are measurable, but the photometric scatter
   and differences between SAP and PDCSAP products limit the precision of
   those measurements.
3. Pixel-centroid and PRF analyses do not consistently identify one of the
   two nearby Gaia sources as the host.
4. The first event's PRF comparison favors TIC 65344135, while the second
   and third favor TIC 65344134; the fourth is less decisive.
5. The host star remains unresolved. A final planet radius should not be
   claimed until host attribution and dilution are better constrained.
6. These analyses do not by themselves rule out an eclipsing binary or
   establish that the candidate is a confirmed planet.

## 10. Recommended next validation steps

The highest-priority work is to improve the host-source discrimination and
photometric consistency:

- Audit the PRF fitting assumptions, including source coordinates,
  background terms, detector-position registration, and amplitude bounds.
- Test whether the event-dependent PRF preference persists under reasonable
  alternative background and aperture treatments.
- Reconcile SAP and PDCSAP depth differences without treating CROWDSAP as a
  complete deblending solution.
- Preserve separate results for each event rather than forcing a single
  host assignment.
- Seek independent follow-up capable of distinguishing the two nearby
  sources and testing the eclipsing-binary alternative.
