"""Checks the fixed-point reference against floating point on synthetic windows.

Run:  python test_fixed_point.py
"""
import numpy as np
import fixed_point_features as fp

N = fp.N
n = np.arange(N)
rng = np.random.default_rng(0)


def tone(amp, k, phase=0.0):
    return amp * np.cos(2 * np.pi * k * n / N + phase)


def q12(x):
    return np.clip(np.round(x), -2048, 2047).astype(np.int64)


cases = {
    "zero": np.zeros(N),
    "fundamental 1000": tone(1000, 10, 0.3),
    "H1 1000 + H3 300 + H5 100": tone(1000, 10, 0.3) + tone(300, 30, 1.1) + tone(100, 50, 2.0),
    "full-scale H1 2047": tone(2047, 10),
    "full-scale H5 2047": tone(2047, 50),
    "DC offset 500 + H1 1000": 500 + tone(1000, 10),
    "small load H1 15 + noise": tone(15, 10) + rng.normal(0, 2, N),
    "SMPS-like pulses": np.where(np.abs(np.cos(2 * np.pi * 10 * n / N)) > 0.9,
                                 1800 * np.sign(np.cos(2 * np.pi * 10 * n / N)), 0.0),
    "clipped square": np.where(tone(1, 10) >= 0, 2047, -2048),
    "random full-scale": rng.uniform(-2048, 2047, N),
}

wins = np.vstack([q12(v) for v in cases.values()])
fx = fp.extract(wins)
fl = fp.float_reference(wins)

worst = {k: 0.0 for k in ("rms_q4", "crest_q8", "h1_q4", "h3_q4", "h5_q4")}
print(f"{'case':30s} {'rms_q4':>13s} {'crest_q8':>13s} {'h1_q4':>13s} {'h3_q4':>13s} {'h5_q4':>13s}")
for i, name in enumerate(cases):
    row = [f"{name:30s}"]
    for k in worst:
        a, b = int(fx[k][i]), fl[k][i]
        row.append(f"{a:6d}/{b:7.1f}")
        if k == "crest_q8":
            err = abs(a - b) / max(b, 1) * 100 if fx["rms_q4"][i] >= fp.RMS_MIN else 0
        else:
            err = abs(a - b) / 16.0          # report in whole ADC counts
        worst[k] = max(worst[k], err)
    print(" ".join(row))

print("\nworst abs error (ADC counts): rms %.3f  h1 %.3f  h3 %.3f  h5 %.3f;  crest %.2f %%"
      % (worst["rms_q4"], worst["h1_q4"], worst["h3_q4"], worst["h5_q4"], worst["crest_q8"]))

# Limits: RMS within 0.5 count; harmonics within 2 counts (0.1 % of full scale: Q14
# coefficient rounding and truncation inside the Goertzel recursion); crest within 2 %.
ok = (worst["rms_q4"] <= 0.5 and worst["h1_q4"] <= 2.0 and worst["h3_q4"] <= 2.0
      and worst["h5_q4"] <= 2.0 and worst["crest_q8"] <= 2.0)
print("PASS" if ok else "FAIL")
raise SystemExit(0 if ok else 1)
