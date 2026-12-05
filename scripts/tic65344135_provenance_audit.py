from pathlib import Path
from astropy.io import fits
import hashlib
import csv

DATA = Path.home() / "TIC65344134_INVESTIGATION" / "NEIGHBOR_LC"
OUT = Path(__file__).resolve().parents[1] / "results" / "provenance" / "tess_file_inventory.csv"

KEYS = [
    "TELESCOP", "INSTRUME", "OBJECT", "TICID",
    "SECTOR", "CAMERA", "CCD",
    "DATE-OBS", "DATE-END", "TSTART", "TSTOP",
    "RA_OBJ", "DEC_OBJ", "TIMESYS",
    "BJDREFI", "BJDREFF", "ORIGIN", "CREATOR",
    "PROCVER", "DATA_REL", "AUTHOR",
    "CROWDSAP", "FLFRCSAP", "CHECKSUM", "DATASUM"
]

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

if not DATA.exists():
    raise SystemExit(f"Data directory not found: {DATA}")

files = sorted(
    p for p in DATA.rglob("*")
    if p.is_file() and p.name.lower().endswith(
        (".fits", ".fits.gz", ".fit", ".fit.gz")
    )
)

rows = []

for path in files:
    row = {
        "filename": path.name,
        "relative_path": str(path.relative_to(DATA)),
        "file_size_bytes": path.stat().st_size,
        "sha256": sha256(path),
    }

    try:
        with fits.open(path, memmap=True) as hdul:
            row["hdu_count"] = len(hdul)

            for key in KEYS:
                value = ""
                for hdu in hdul:
                    if key in hdu.header:
                        value = str(hdu.header[key])
                        break
                row[key.lower()] = value

        row["audit_status"] = "OK"

    except Exception as exc:
        row["audit_status"] = f"ERROR: {exc}"

    rows.append(row)

fields = [
    "filename", "relative_path", "file_size_bytes", "sha256",
    "hdu_count", *[k.lower() for k in KEYS], "audit_status"
]

OUT.parent.mkdir(parents=True, exist_ok=True)

with OUT.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print(f"Data directory: {DATA}")
print(f"FITS files found: {len(files)}")
print(f"Inventory saved: {OUT}")
print()

for row in rows:
    print(
        f"{row['filename']} | "
        f"Sector={row.get('sector', '')} | "
        f"Camera={row.get('camera', '')} | "
        f"CCD={row.get('ccd', '')} | "
        f"Status={row['audit_status']}"
    )

print()
print("SHA-256 checksums were calculated for every discovered file.")
