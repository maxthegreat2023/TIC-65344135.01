from pathlib import Path
from astroquery.gaia import Gaia

OUT = Path.home() / "TIC65344134_PLANET_CHARACTERIZATION"
OUT.mkdir(exist_ok=True)

SOURCE_IDS = [
    5070615819605296896,
    5070615819605297024
]

ids = ",".join(map(str, SOURCE_IDS))

query = f"""
SELECT
    source_id,
    teff_gspphot,
    teff_gspphot_lower,
    teff_gspphot_upper,
    logg_gspphot,
    mh_gspphot,
    distance_gspphot,
    azero_gspphot,
    ebpminrp_gspphot,
    mass_flame,
    radius_flame,
    lum_flame,
    age_flame,
    flags_flame
FROM gaiadr3.astrophysical_parameters
WHERE source_id IN ({ids})
"""

print("Querying Gaia DR3 astrophysical parameters...")
print("This may take a little while.")

try:
    job = Gaia.launch_job_async(query)
    result = job.get_results()

    print("\nRows returned:", len(result))
    print(result)

    output = OUT / "GAIA_DR3_STELLAR_PARAMETERS.csv"
    result.write(output, format="csv", overwrite=True)

    print("\nSaved:", output)

except Exception as exc:
    print("\nGaia query failed:")
    print(repr(exc))
