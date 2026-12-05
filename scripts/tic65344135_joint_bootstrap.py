from pathlib import Path
from astropy.io import fits
from scipy.optimize import least_squares
import batman
import numpy as np

BASE = Path.home() / "TIC65344134_INVESTIGATION" / "NEIGHBOR_LC"
EVENTS = [(106, 4241.735471), (108, 4315.492237)]

A_RS = 46.738
RSTAR = 0.9583
CONVERSION = 109.076
PERIOD = 36.878316
EXPOSURE = 30 / 1440
U = [0.35, 0.20]
NBOOT = 300
rng = np.random.default_rng(65344135)

datasets = []

for sector, center in EVENTS:
    f = next(BASE.rglob(f"*s{sector:04d}*65344135*_lc.fits"))
    with fits.open(f) as h:
        d = h[1].data
        time = np.asarray(d["TIME"], float)
        flux = np.asarray(d["PDCSAP_FLUX"], float)
        quality = np.asarray(d["QUALITY"])

    dt = time - center
    use = (
        (quality == 0) & np.isfinite(dt)
        & np.isfinite(flux) & (np.abs(dt) <= 0.45)
    )
    t = dt[use]
    y = flux[use]
    y /= np.nanmedian(y)
    datasets.append((sector, t, y))

def model_flux(t, rp, b, base, slope, shift):
    p = batman.TransitParams()
    p.t0 = shift
    p.per = PERIOD
    p.rp = rp
    p.a = A_RS
    p.inc = np.degrees(np.arccos(b / A_RS))
    p.ecc = 0.0
    p.w = 90.0
    p.limb_dark = "quadratic"
    p.u = U

    m = batman.TransitModel(
        p, t, supersample_factor=15, exp_time=EXPOSURE
    )
    return (base + slope*t) * m.light_curve(p)

def fit(ys, start):
    def residual(p):
        rp, b = p[:2]
        out = []
        for i, (_, t, _) in enumerate(datasets):
            base, slope, shift = p[2+3*i:5+3*i]
            out.extend(ys[i] - model_flux(
                t, rp, b, base, slope, shift
            ))
        return np.asarray(out)

    lower = [0.01, 0.0, 0.95, -0.05, -0.05,
             0.95, -0.05, -0.05]
    upper = [0.20, 0.99, 1.05, 0.05, 0.05,
             1.05, 0.05, 0.05]

    return least_squares(
        residual, start, bounds=(lower, upper),
        loss="soft_l1", f_scale=0.003, max_nfev=5000
    )

# Original joint fit
original_ys = [y.copy() for _, _, y in datasets]
initial = [
    0.0706278, 0.49339,
    1.0, 0.0, -0.00624,
    1.0, 0.0, 0.00011
]
best = fit(original_ys, initial)
pbest = best.x

residual_series = []
model_series = []

for i, (_, t, y) in enumerate(datasets):
    base, slope, shift = pbest[2+3*i:5+3*i]
    predicted = model_flux(t, pbest[0], pbest[1],
                           base, slope, shift)
    model_series.append(predicted)
    residual_series.append(y - predicted)

def block_resample(residual, block):
    residual = residual - np.median(residual)
    n = len(residual)
    pieces = []
    while sum(map(len, pieces)) < n:
        start = rng.integers(0, n)
        idx = (start + np.arange(block)) % n
        pieces.append(residual[idx])
    return np.concatenate(pieces)[:n]

print("Original radius:",
      pbest[0] * RSTAR * CONVERSION, "Earth radii")

for block in [10, 20]:
    radii = []
    impacts = []
    successes = 0

    for trial in range(NBOOT):
        synthetic = []
        for i in range(2):
            noise = block_resample(residual_series[i], block)
            synthetic.append(model_series[i] + noise)

        result = fit(synthetic, pbest)

        if result.success and np.all(np.isfinite(result.x)):
            successes += 1
            radii.append(result.x[0] * RSTAR * CONVERSION)
            impacts.append(result.x[1])

    radii = np.asarray(radii)
    impacts = np.asarray(impacts)

    print(f"\nBLOCK LENGTH: {block} cadences")
    print(f"Successful fits: {successes}/{NBOOT}")
    print(f"Radius median: {np.median(radii):.4f} Earth radii")
    print("Radius 95% interval:",
          np.percentile(radii, [2.5, 97.5]))
    print(f"Radius standard deviation: {np.std(radii, ddof=1):.4f}")
    print("Impact parameter 95% interval:",
          np.percentile(impacts, [2.5, 97.5]))
