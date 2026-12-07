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


ARTIFACT_PROVENANCE = {
    "clean_difference_results.csv": {
        "description": "Cleaned difference-image centroid and flux-deficit measurements.",
        "source": "TIC65344134_INVESTIGATION/CLEAN_DIFFERENCE/clean_difference_results.csv",
        "generator": "tic65344134_clean_difference.py",
        "status": "script_output_path_confirmed",
    },
    "consistent_event_depths.csv": {
        "description": "Event-depth measurements comparing SAP and PDCSAP products.",
        "source": "TIC65344134_INVESTIGATION/DEPTH_AUDIT/consistent_event_depths.csv",
        "generator": "tic65344134_consistent_depth_audit.py",
        "status": "script_output_path_confirmed",
        "identity_override": "parsed_data_equivalent_not_byte_identical",
        "notes": "Parsed table values and structure were independently compared and found identical. Original uses CRLF line endings; repository copy uses LF.",
    },
    "event_measurements.csv": {
        "description": "Transit-window and baseline measurements for individual events.",
        "source": "TIC65344134_INVESTIGATION/EVENT_MEASUREMENTS/event_measurements.csv",
        "generator": "tic65344134_measure_events.py",
        "status": "script_output_path_confirmed",
    },
    "gaia_dr3_spectroscopy.csv": {
        "description": "Gaia DR3 spectroscopy and radial-velocity catalog measurements.",
        "source": "TIC65344134_INVESTIGATION/SPECTROSCOPY_AUDIT/gaia_dr3_spectroscopy.csv",
        "generator": "tic65344134_gaia_spectroscopy.py",
        "status": "script_output_path_confirmed",
    },
    "gaia_radius_inputs.csv": {
        "description": "Gaia DR3 astrometric and stellar-radius inputs for the two nearby sources.",
        "source": "TIC65344134_INVESTIGATION/GAIA_RADIUS_CROSSCHECK/gaia_radius_inputs.csv",
        "generator": None,
        "status": "interactive_query_recovered",
        "notes": "Shell history preserves the Gaia DR3 TAP query joining gaiadr3.gaia_source and gaiadr3.astrophysical_parameters on source_id, and the Astropy Table.write CSV output operation. No standalone generating script was identified.",
    },
    "independent_event_fits.csv": {
        "description": "Individual event-fit parameter summaries.",
        "source": "TIC65344134_INVESTIGATION/INDEPENDENT_EVENT_FITS/independent_event_fits.csv",
        "generator": "tic65344134_independent_event_fits.py",
        "status": "script_output_path_confirmed",
    },
    "local_centroid_results.csv": {
        "description": "Local pixel-centroid measurements for individual events.",
        "source": "TIC65344134_INVESTIGATION/LOCAL_CENTROIDS/local_centroid_results.csv",
        "generator": "tic65344134_local_centroids.py",
        "status": "script_output_path_confirmed",
    },
    "prf_block_bootstrap_results.csv": {
        "description": "Block-bootstrap results for PRF target-versus-neighbor comparisons.",
        "source": "TIC65344134_INVESTIGATION/PRF_EVENT_TEST/BLOCK_BOOTSTRAP/block_bootstrap_results.csv",
        "generator": "tic65344134_prf_block_bootstrap.py",
        "status": "script_output_path_confirmed",
    },
    "prf_hypothesis_comparison.csv": {
        "description": "PRF model comparison for target and neighboring-source hypotheses.",
        "source": "TIC65344134_INVESTIGATION/PRF_EVENT_TEST/prf_hypothesis_comparison.csv",
        "generator": None,
        "status": "not_identified",
        "notes": "The original table is preserved and its contents are inventoried. Inspected PRF scripts and shell-history references did not establish its generating operation.",
    },
    "refitted_event_parameters.csv": {
        "description": "Refitted event centers, depths, durations, and timing residuals.",
        "source": "TIC65344134_INVESTIGATION/EPHEMERIS_STACK/refitted_event_parameters.csv",
        "generator": "tic65344134_refined_ephemeris_stack.py",
        "status": "script_output_path_confirmed",
    },
    "sap_event_fits.csv": {
        "description": "Individual SAP event-fit summaries.",
        "source": "TIC65344134_INVESTIGATION/SAP_EVENT_FITS/sap_event_fits.csv",
        "generator": "tic65344134_sap_event_fits.py",
        "status": "script_output_path_confirmed",
    },
    "two_star_bootstrap_results.csv": {
        "description": "Two-source PRF bootstrap comparison results.",
        "source": "TIC65344134_INVESTIGATION/PRF_EVENT_TEST/TWO_STAR_FIT/two_star_bootstrap_results.csv",
        "generator": "tic65344134_two_star_fit.py",
        "status": "script_output_path_confirmed",
    },
    "prf_all_events_comparison.png": {
        "description": "PRF-based host-localization comparison across the analyzed events.",
        "source": "TIC65344134_INVESTIGATION/PRF_EVENT_TEST/prf_visual_comparison/all_events_comparison.png",
        "generator": "tic65344134_prf_visual_comparison.py",
        "status": "script_output_path_confirmed",
    },
    "amplitude_evolution.png": {
        "description": "Spatial evolution of fitted event amplitudes.",
        "source": "TIC65344134_INVESTIGATION/PRF_EVENT_TEST/SPATIAL_EVOLUTION/amplitude_evolution.png",
        "generator": "tic65344134_event_spatial_evolution.py",
        "status": "script_output_path_confirmed",
    },
    "event_flux_diagnostics.png": {
        "description": "Flux diagnostics across the analyzed events.",
        "source": "TIC65344134_INVESTIGATION/PRF_EVENT_TEST/SPATIAL_EVOLUTION/event_flux_diagnostics.png",
        "generator": "tic65344134_event_flux_diagnostics.py",
        "status": "script_output_path_confirmed",
    },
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
for filename, info in ARTIFACT_PROVENANCE.items():
    matches = list(ROOT.rglob(filename))
    if len(matches) != 1:
        raise RuntimeError(
            f"Expected exactly one repository artifact named {filename}; "
            f"found {len(matches)}"
        )

    artifact_path = matches[0]
    record = file_record(artifact_path)

    original_path = Path.home() / info["source"]
    if not original_path.is_file():
        raise FileNotFoundError(
            f"Original source file missing for {filename}: {original_path}"
        )

    original_hash = sha256(original_path)
    generator_name = info["generator"]
    generator_path = (
        Path.home() / generator_name if generator_name else None
    )
    generator_exists = bool(
        generator_path and generator_path.is_file()
    )

    if "identity_override" in info:
        identity_status = info["identity_override"]
    elif record["sha256"] == original_hash:
        identity_status = "exact_sha256_match_to_original"
    else:
        identity_status = "hash_mismatch_requires_review"

    record.update({
        "description": info["description"],
        "original_source_path": str(original_path),
        "original_source_size_bytes": original_path.stat().st_size,
        "original_source_sha256": original_hash,
        "artifact_identity_status": identity_status,
        "generating_script": (
            str(generator_path) if generator_path else None
        ),
        "generator_script_sha256": (
            sha256(generator_path) if generator_exists else None
        ),
        "generator_file_status": (
            "present" if generator_exists
            else "not_applicable" if generator_path is None
            else "not_found"
        ),
        "generation_status": info["status"],
        "input_linkage_status": "not_fully_verified",
        "provenance_notes": info.get("notes", ""),
    })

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
        "script_output_path_confirmed": "The historical script contains the output path for the original artifact.",
        "interactive_query_recovered": "Shell history preserves the interactive query and output operation, but no standalone generating script was identified.",
        "not_identified": "The original artifact is preserved, but its generating operation has not been identified.",
    },
    "tess_inputs": tess_inputs,
    "analysis_scripts": scripts,
    "research_artifacts": artifacts,
    "limitations": [
        "The local FITS inventory does not establish the exact input-to-output lineage of every historical research table or figure.",
        "Historical generating scripts are external to the repository; their paths and hashes are recorded where identified.",
        "The generating operation for prf_hypothesis_comparison.csv remains unidentified.",
        "The Gaia radius-input table was produced by an interactive query recovered from shell history, not a preserved standalone script.",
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
