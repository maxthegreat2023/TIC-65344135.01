# Data Provenance Record

## 1. Scope

This directory records the local TESS light-curve files audited for
the independent investigation of TIC 65344135.01.

It also documents the Gaia DR3 catalog query used to characterize
the two nearby candidate host stars.

The inventory is limited to the files found in:

`~/TIC65344134_INVESTIGATION/NEIGHBOR_LC`

It is not claimed to represent every data product used during the
full investigation.

## 2. TESS file inventory

The file `tess_file_inventory.csv` records the five FITS files found
during the local audit.

Each entry includes:

- Original filename and relative path
- File size in bytes
- SHA-256 checksum
- FITS header metadata where available
- FITS HDU count
- Audit status

All five files were successfully opened and audited.

### Sector 97

Three products were found:

1. QLP FFI light curve:
   `hlsp_qlp_tess_ffi_s0097-0000000065344135_tess_v01_llc.fits`

2. SPOC fast-cadence light curve:
   `tess2025258001959-s0097-0000000065344135-0294-a_fast-lc.fits`

3. SPOC standard-cadence light curve:
   `tess2025258001959-s0097-0000000065344135-0294-s_lc.fits`

The two SPOC files correspond to the same observing sector and
should be treated as different data products, not independent
observing epochs.

The SPOC files identify Camera 2, CCD 3, and data release 132.
Their recorded processing versions are:

- Fast cadence: `spoc-5.0.125-20250926-1-g23c28a1a78`
- Standard cadence: `spoc-5.0.125-20250926`

The QLP file identifies Sector 97, Camera 2, and CCD 3. Some
observation-date and pipeline metadata fields were not available
in the inspected headers.

### Sector 106

File:

`tess2026192185000-s0106-0000000065344135-0308-s_lc.fits`

Recorded metadata:

- Sector: 106
- Camera: 3
- CCD: 4
- Data release: 144
- Processing version: `spoc-5.0.126-20251212`
- Observation start: 2026-07-11T22:18:17.909
- Observation end: 2026-08-09T09:01:20.173

### Sector 108

File:

`tess2026250081459-s0108-0000000065344135-0310-s_lc.fits`

Recorded metadata:

- Sector: 108
- Camera: 2
- CCD: 4
- Data release: 146
- Processing version: `spoc-6.1.1-20261030`
- Observation start: 2026-09-07T11:39:55.560
- Observation end: 2026-10-04T20:25:18.037

The Sector 108 processing version differs from the versions
recorded for Sectors 97 and 106. This should be considered when
comparing measurements across sectors.

All observation times above are copied from the FITS headers.
The light-curve time system is recorded as TDB.

## 3. File integrity

The CSV inventory contains a SHA-256 checksum for each audited
file.

These checksums can be used to determine whether a local file
matches the file that was originally audited.

To regenerate the inventory, run the permanent audit script
from the repository root:

    python scripts/tic65344135_provenance_audit.py

The script requires Astropy, which is included in
`requirements.txt`. It searches recursively under:

    ~/TIC65344134_INVESTIGATION/NEIGHBOR_LC

If the FITS files are stored elsewhere, edit the `DATA` path near
the top of the script before running it. The inventory is written
to `results/provenance/tess_file_inventory.csv`, relative to the
script's repository location.

The checksums identify the local files; they do not independently
establish the original download source.

## 4. Gaia DR3 catalog provenance

The stellar characterization script is:

`scripts/tic65344134_65344135_gaia_stellar.py`

It queries the Gaia DR3 table:

`gaiadr3.astrophysical_parameters`

The two queried source identifiers are:

| Source | Gaia DR3 source_id |
|---|---:|
| TIC 65344134 | 5070615819605296896 |
| TIC 65344135 | 5070615819605297024 |

The query retrieves:

- `source_id`
- `teff_gspphot` and its lower and upper bounds
- `logg_gspphot`
- `mh_gspphot`
- `distance_gspphot`
- `azero_gspphot`
- `ebpminrp_gspphot`
- `mass_flame`
- `radius_flame`
- `lum_flame`
- `age_flame`
- `flags_flame`

The query is executed asynchronously using
`astroquery.gaia.Gaia.launch_job_async`.

The returned table is written by the script to:

`~/TIC65344134_PLANET_CHARACTERIZATION/GAIA_DR3_STELLAR_PARAMETERS.csv`

The query uses Gaia DR3 catalog data. It does not constitute
new spectroscopic observations of either star.

## 5. Acquisition and archival limitations

The local FITS files and their headers establish the filenames,
observing sectors, available processing metadata, and file
checksums.

However, the current audit did not recover or preserve:

- Original MAST download URLs
- MAST observation or product identifiers beyond those encoded
  in the filenames
- Original download timestamps
- A Gaia archive job identifier
- A timestamped copy of the exact Gaia query result at retrieval

These items should not be inferred from filenames or reconstructed
without verification.

The Gaia query can be rerun, but catalog services and returned
metadata may change over time.

## 6. Scientific interpretation

The TESS products provide photometric measurements used to
investigate the recurring transit-like signal.

The Gaia DR3 query provides catalog-based stellar parameters
for the two nearby sources relevant to host attribution.

Neither the presence of a recurring signal nor the catalog
parameters alone establish which star hosts the signal.

The candidate remains unconfirmed, host attribution remains
unresolved, and an eclipsing-binary explanation has not been
excluded.
