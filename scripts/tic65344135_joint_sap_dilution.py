from pathlib import Path
from astropy.io import fits
from scipy.optimize import least_squares
import batman
import numpy as np

BASE = Path.home() / "TIC65344134_INVESTIGATION" / "NEIGHBOR_LC"

EVENTS = [
    (106, 4241.735471),
    (108, 4315.492237),
]

A_RS = 46.738
RSTAR = 0.9583
RSUN_REARTH = 109.076
PERIOD = 36.878316
EXPOSURE = 30 / 1440
U = [0.35, 0.20]

datasets = []

for sector, center in EVENTS:
    f = next(BASE.rglob(f"*s{sector:04d}*65344135*_lc.fits"))

    with fits.open(f) as h:
        d = h[1].data
        time = np.asarray(d["TIME"], float)
        flux = np.asarray(d["SAP_FLUX"], float)
        quality = np.asarray(d["QUALITY"])
        crowd = float(h[1].header["CROWDSAP"])

    dt = time - center
    use = (
        (quality == 0)
        & np.isfinite(dt)
        & np.isfinite(flux)
        & (np.abs(dt) <= 0.45)
    )

    t = dt[use]
    y = flux[use]
    y = y / np.nanmedian(y)

    datasets.append((sector, t, y, crowd))
    print(f"Sector {sector}: CROWDSAP={crowd:.6f}, cadences={len(t)}")

def make_residual(p):
    rp, b = p[:2]
    residuals = []

    for i, (sector, t, y, crowd) in enumerate(datasets):
        base, slope, shift = p[2 + 3*i:5 + 3*i]

        params = batman.TransitParams()
        params.t0 = shift
        params.per = PERIOD
        params.rp = rp
        params.a = A_RS
        params.inc = np.degrees(np.arccos(b / A_RS))
        params.ecc = 0.0
        params.w = 90.0
        params.limb_dark = "quadratic"
        params.u = U

        tm = batman.TransitModel(
            params, t,
            supersample_factor=15,
            exp_time=EXPOSURE
        )

        transit = tm.light_curve(params)
        diluted = 1.0 - crowd * (1.0 - transit)
        predicted = (base + slope*t) * diluted

        residuals.extend(y - predicted)

    return np.asarray(residuals)

initial = [
    0.073, 0.55,
    1.0, 0.0, 0.0,
    1.0, 0.0, 0.0
]

lower = [
    0.01, 0.0,
    0.95, -0.05, -0.05,
    0.95, -0.05, -0.05
]

upper = [
    0.20, 0.99,
    1.05, 0.05, 0.05,
    1.05, 0.05, 0.05
]

result = least_squares(
    make_residual,
    initial,
    bounds=(lower, upper),
    loss="soft_l1",
    f_scale=0.003,
    max_nfev=10000
)

p = result.x
rp, b = p[:2]
radius = rp * RSTAR * RSUN_REARTH

print("\n===== JOINT SAP + DILUTION FIT =====")
print("Fit success:", result.success)
print(f"Shared Rp/R*: {rp:.7f}")
print(f"Shared impact parameter: {b:.5f}")
print(f"Shared planet radius: {radius:.3f} Earth radii")

for i, (sector, t, y, crowd) in enumerate(datasets):
    base, slope, shift = p[2 + 3*i:5 + 3*i]

    params = batman.TransitParams()
    params.t0 = shift
    params.per = PERIOD
    params.rp = rp
    params.a = A_RS
    params.inc = np.degrees(np.arccos(b / A_RS))
    params.ecc = 0.0
    params.w = 90.0
    params.limb_dark = "quadratic"
    params.u = U

    tm = batman.TransitModel(
        params, t,
        supersample_factor=15,
        exp_time=EXPOSURE
    )

    transit = tm.light_curve(params)
    predicted = (base + slope*t) * (
        1.0 - crowd * (1.0 - transit)
    )
    residual = y - predicted

    mad = 1.4826*np.median(
        np.abs(residual - np.median(residual))
    )

    print(f"\nSector {sector}")
    print(f"CROWDSAP: {crowd:.6f}")
    print(f"Timing adjustment: {shift*1440:.2f} minutes")
    print(f"Baseline slope: {slope:.7f} per day")
    print(f"Residual MAD: {mad*1e6:.1f} ppm")
    print(f"Cadences: {len(t)}")
