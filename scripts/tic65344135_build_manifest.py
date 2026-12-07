from pathlib import Path
import csv
import hashlib
import json
import struct
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "provenance" / "analysis_manifest.json"
INVENTORY = ROOT / "results" / "provenance" / "tess_file_inventory.csv"


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def file_record(path):
    record = {
        "path": str(path.relative_to(ROOT)),
        "size_bytes": path.stat().st_size,
        "sha256": sha256(path),
    }

    if path.suffix.lower() == ".png":
        data = path.read_bytes()
        width, height = struct.unpack(">II", data[16:24])
        record["format"] = "PNG"
        record["width_pixels"] = width
        record["height_pixels"] = height

    elif path.suffix.lower() == ".csv":
        with path.open(newline="", encoding="utf-8-sig") as f:
            record["format"] = "CSV"
            record["data_rows"] = max(
                sum(1 for _ in csv.reader(f)) - 1, 0
            )

    return record


SCRIPT_INFO = {
    "tic65344134_65344135_gaia_stellar.py": {
        "purpose": "Query Gaia DR3 stellar parameters for the two nearby candidate sources.",
        "input": "Gaia Archive query using the two documented Gaia DR3 source IDs.",
        "output": "~/TIC65344134_PLANET_CHARACTERIZATION/GAIA_DR3_STELLAR_PARAMETERS.csv",
        "output_location": "external_to_repository",
        "provenance": "script_path_verified",
    },
    "tic65344135_joint_batman.py": {
        "purpose": "Joint BATMAN transit fit to the Sector 106 and Sector 108 target light curves.",
        "input": "~/TIC65344134_INVESTIGATION/NEIGHBOR_LC/*s0106*65344135*_lc.fits and *s0108*65344135*_lc.fits",
        "output": "Fit results printed to standard output.",
        "output_location": "not_saved_by_this_script",
        "provenance": "input_pattern_verified",
    },
    "tic65344135_joint_bootstrap.py": {
        "purpose": "Block-bootstrap uncertainty analysis of the joint two-event transit fit.",
        "input": "Sector 106 and Sector 108 target light curves under ~/TIC65344134_INVESTIGATION/NEIGHBOR_LC/",
        "output": "Bootstrap summaries printed to standard output.",
        "output_location": "not_saved_by_this_script",
        "provenance": "input_pattern_verified",
    },
    "tic65344135_joint_limb_sensitivity.py": {
        "purpose": "Compare joint transit fits under three quadratic limb-darkening coefficient pairs.",
        "input": "External ~/tic65344135_joint_batman.py, executed by this script.",
        "output": "Sensitivity results printed to standard output.",
        "output_location": "not_saved_by_this_script",
        "provenance": "external_dependency_verified",
        "caveat": "The executed external file is not the repository copy of joint_batman.py.",
    },
    "tic65344135_joint_sap_dilution.py": {
        "purpose": "Joint SAP-flux transit fit with explicit CROWDSAP dilution.",
        "input": "Sector 106 and Sector 108 target light curves under ~/TIC65344134_INVESTIGATION/NEIGHBOR_LC/",
        "output": "Fit results printed to standard output.",
        "output_location": "not_saved_by_this_script",
        "provenance": "input_pattern_verified",
    },
    "tic65344135_provenance_audit.py": {
        "purpose": "Inventory local TESS FITS files, extract selected metadata, and calculate SHA256 hashes.",
        "input": "~/TIC65344134_INVESTIGATION/NEIGHBOR_LC/",
        "output": "results/provenance/tess_file_inventory.csv",
        "output_location": "repository",
        "provenance": "input_and_output_paths_verified",
    },
}

ARTIFACT_INFO = {
    "clean_difference_results.csv": (
        "Cleaned difference-image centroid and flux-deficit measurements.",
        "not_verified",
    ),
    "consistent_event_depths.csv": (
        "Event-depth measurements comparing SAP and PDCSAP products.",
        "not_verified",
    ),
    "event_measurements.csv": (
        "Transit-window and baseline measurements for individual events.",
        "not_verified",
    ),
    "gaia_dr3_spectroscopy.csv": (
        "Gaia DR3 spectroscopy and radial-velocity catalog measurements.",
        "not_verified",
    ),
    "gaia_radius_inputs.csv": (
        "Gaia DR3 stellar parameters used in radius and host-star characterization.",
        "not_verified",
    ),
    "independent_event_fits.csv": (
        "Individual event-fit parameter summaries.",
        "not_verified",
    ),
    "local_centroid_results.csv": (
        "Local pixel-centroid measurements for individual events.",
        "not_verified",
    ),
    "prf_block_bootstrap_results.csv": (
        "Block-bootstrap results for PRF target-versus-neighbor comparisons.",
        "not_verified",
    ),
    "prf_hypothesis_comparison.csv": (
        "PRF model comparison for target and neighboring-source hypotheses.",
        "not_verified",
    ),
    "refitted_event_parameters.csv": (
        "Refitted event centers, depths, durations, and timing residuals.",
        "not_verified",
    ),
    "sap_event_fits.csv": (
        "Individual SAP event-fit summaries.",
        "not_verified",
    ),
    "two_star_bootstrap_results.csv": (
        "Two-source PRF bootstrap comparison results.",
        "not_verified",
    ),
    "prf_all_events_comparison.png": (
        "PRF-based host-localization comparison across the analyzed events.",
        "not_verified",
    ),
    "amplitude_evolution.png": (
        "Spatial evolution of fitted event amplitudes.",
        "not_verified",
    ),
    "event_flux_diagnostics.png": (
        "Flux diagnostics across the analyzed events.",
        "not_verified",
    ),
}

scripts = []
for filename, info in SCRIPT_INFO.items():
    path = ROOT / "scripts" / filename
    scripts.append({
        "path": str(path.relative_to(ROOT)),
        "sha256": sha256(path),
        **info,
    })

artifacts = []
for filename, (description, provenance) in ARTIFACT_INFO.items():
    matches = list(ROOT.rglob(filename))
    if len(matches) != 1:
        raise RuntimeError(
            f"Expected exactly one artifact named {filename}; found {len(matches)}"
        )

    record = file_record(matches[0])
    record["description"] = description
    record["generating_script"] = None
    record["generation_status"] = provenance
    record["input_linkage"] = (
        "Exact input-to-artifact relationship has not been verified."
    )
    artifacts.append(record)

with INVENTORY.open(newline="", encoding="utf-8-sig") as f:
    tess_inputs = list(csv.DictReader(f))

for item in tess_inputs:
    item["repository_inventory"] = str(INVENTORY.relative_to(ROOT))
    item["input_role"] = "audited_local_TESS_FITS_file"

manifest = {
    "manifest_version": "1.0",
    "project": "Independent analysis of TESS candidate TIC 65344135.01",
    "target": "TIC 65344135.01",
    "nearby_companion": "TIC 65344134",
    "generated_utc": datetime.now(timezone.utc).isoformat(),
    "repository_root": ".",
    "scientific_status": {
        "signal": "Recurring transit-like signal under investigation.",
        "host_attribution": "Unresolved between nearby sources.",
        "planet_status": "Unconfirmed candidate.",
        "eclipsing_binary": "Not ruled out.",
        "planet_radius": "Conditional model-dependent estimate; not a definitive measurement.",
    },
    "provenance_definitions": {
        "script_path_verified": "The script and its documented input or output path are visible in the repository code.",
        "input_pattern_verified": "The script contains the stated input path or file-selection pattern.",
        "external_dependency_verified": "The script explicitly executes an external file.",
        "not_verified": "The artifact exists, but its exact generating script and input chain have not been established.",
    },
    "tess_inputs": tess_inputs,
    "analysis_scripts": scripts,
    "research_artifacts": artifacts,
    "limitations": [
        "The local FITS inventory does not establish the exact input-to-output lineage of every historical research table or figure.",
        "Several table and figure generating scripts are not preserved in the repository.",
        "The Gaia query script writes its CSV output outside this repository.",
        "The limb-darkening script executes an external home-directory script.",
        "The joint BATMAN, bootstrap, and SAP scripts print results rather than saving their results directly to the listed repository tables.",
        "File hashes identify the recorded file versions but do not independently establish scientific validity.",
    ],
}

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(
    json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8",
)

print("Manifest created:", OUT)
print("TESS inputs:", len(tess_inputs))
print("Analysis scripts:", len(scripts))
print("Research artifacts:", len(artifacts))
print("JSON bytes:", OUT.stat().st_size)
print("SHA256:", sha256(OUT))
