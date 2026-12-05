from pathlib import Path
exec(open(
    str(Path.home() / "tic65344135_joint_batman.py")
).read().split("def make_residual")[0])

from scipy.optimize import least_squares
import batman
import numpy as np

LIMB_CASES = {
    "Original": [0.35, 0.20],
    "Alternative": [0.25, 0.25],
    "Stronger linear": [0.45, 0.15],
}

def fit_case(u):
    def residual(p):
        rp, b = p[:2]
        out = []

        for i, (sector, t, y) in enumerate(datasets):
            base, slope, shift = p[2+3*i:5+3*i]

            params = batman.TransitParams()
            params.t0 = shift
            params.per = PERIOD
            params.rp = rp
            params.a = A_RS
            params.inc = np.degrees(np.arccos(b/A_RS))
            params.ecc = 0.0
            params.w = 90.0
            params.limb_dark = "quadratic"
            params.u = u

            model = batman.TransitModel(
                params, t,
                supersample_factor=15,
                exp_time=EXPOSURE
            )
            predicted = (base+slope*t)*model.light_curve(params)
            out.extend(y-predicted)

        return np.asarray(out)

    initial = [
        0.0706272, 0.49335,
        1.0, 0.0, -0.00624,
        1.0, 0.0, 0.00011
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
        residual, initial,
        bounds=(lower, upper),
        loss="soft_l1",
        f_scale=0.003,
        max_nfev=10000
    )

    rp, b = result.x[:2]
    radius = rp * RSTAR * RSUN_REARTH

    return result, radius, b

print("\n===== JOINT LIMB-DARKENING SENSITIVITY =====")

for name, u in LIMB_CASES.items():
    result, radius, b = fit_case(u)

    print(f"\n{name}: u={u}")
    print(f"Fit success: {result.success}")
    print(f"Rp/R*: {result.x[0]:.7f}")
    print(f"Impact parameter: {b:.5f}")
    print(f"Planet radius: {radius:.4f} Earth radii")

    for i, (sector, t, y) in enumerate(datasets):
        base, slope, shift = result.x[2+3*i:5+3*i]

        params = batman.TransitParams()
        params.t0 = shift
        params.per = PERIOD
        params.rp = result.x[0]
        params.a = A_RS
        params.inc = np.degrees(np.arccos(b/A_RS))
        params.ecc = 0.0
        params.w = 90.0
        params.limb_dark = "quadratic"
        params.u = u

        model = batman.TransitModel(
            params, t,
            supersample_factor=15,
            exp_time=EXPOSURE
        )

        residuals = y-(base+slope*t)*model.light_curve(params)
        mad = 1.4826*np.median(
            np.abs(residuals-np.median(residuals))
        )

        print(f"Sector {sector} residual MAD: {mad*1e6:.1f} ppm")
