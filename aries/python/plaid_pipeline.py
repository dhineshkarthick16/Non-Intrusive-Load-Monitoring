"""
plaid_pipeline.py
-----------------
Validate the ARIES NILM pipeline on the public PLAID 2017 dataset.

Steps
  1. load each submetered PLAID record (current, 30 kHz, 60 Hz mains)
  2. resample to 2.4 kHz (40 samples / mains cycle) so a 400-sample window is
     10 cycles and Goertzel bins 10/30/50 are H1/H3/H5, as on ARIES at 50 Hz/2 kHz
  3. emulate the ARIES front end: amps -> 12-bit signed counts with one fixed gain
  4. bit-exact fixed-point features (fixed_point_features.py)
  5. teacher = soft-voting GradientBoosting + ExtraTrees; student = depth-limited
     tree trained on teacher labels (distillation)
  6. grouped cross-validation by house (no house in both train and test)
  7. compare RMS+crest (2 features) vs +H1/H3/H5 (5 features)

Usage
  python plaid_pipeline.py --data ../data/plaid  [--fs-amps 20] [--folds 5]
"""
import argparse
import json
import os
from collections import Counter

import numpy as np
import pandas as pd
from scipy.signal import resample_poly
from sklearn.ensemble import ExtraTreesClassifier, GradientBoostingClassifier, VotingClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.tree import DecisionTreeClassifier

import fixed_point_features as fp
import plaid_loader

FS_IN = 30000
FS_OUT = 2400                       # 40 samples per 60 Hz cycle
UP, DOWN = 2, 25                    # 30000 * 2 / 25 = 2400
SKIP_SECONDS = 0.5                  # records are ~2 s "off-on": the end is the on-state
MAX_WINDOWS_PER_RECORD = 4          # windows counted back from the end of the record


def to_counts(current_amps, fs_amps):
    """Fixed-gain front end: +/- fs_amps peak maps to +/-2047 counts, then clips."""
    k = 2047.0 / fs_amps
    return np.clip(np.round(current_amps * k), -2048, 2047).astype(np.int64)


def windows_from_record(i_amps, fs_amps):
    x = resample_poly(np.asarray(i_amps, dtype=np.float64), UP, DOWN)
    x = x[int(SKIP_SECONDS * FS_OUT):]
    n_win = min(len(x) // fp.N, MAX_WINDOWS_PER_RECORD)
    if n_win == 0:
        return None
    w = x[len(x) - n_win * fp.N:].reshape(n_win, fp.N)     # last n_win full windows
    return to_counts(w, fs_amps)


def build_dataset(records, fs_amps):
    rows, wins = [], []
    for rec in records:
        w = windows_from_record(rec["current"], fs_amps)
        if w is None:
            continue
        wins.append(w)
        for j in range(len(w)):
            rows.append({"record": rec["id"], "house": rec["house"], "label": rec["label"]})
    W = np.vstack(wins)
    meta = pd.DataFrame(rows)
    feats = fp.extract(W)
    for k in fp.FEATURES_5:
        meta[k] = feats[k]
    meta["clipped"] = (np.abs(W) >= 2047).any(axis=1)
    return meta


def teacher():
    gb = GradientBoostingClassifier(n_estimators=150, max_depth=3, random_state=0)
    et = ExtraTreesClassifier(n_estimators=300, min_samples_leaf=2, random_state=0, n_jobs=-1)
    return VotingClassifier([("gb", gb), ("et", et)], voting="soft", weights=[1, 1])


def evaluate(df, features, depths, folds, seed=0):
    X = df[features].to_numpy(dtype=np.int64)
    y = df["label"].to_numpy()
    groups = df["house"].to_numpy()
    cv = StratifiedGroupKFold(n_splits=folds, shuffle=True, random_state=seed)
    res = {"teacher": []}
    res.update({f"student_d{d}": [] for d in depths})
    preds = {k: np.empty(len(y), dtype=object) for k in res}
    for tr, te in cv.split(X, y, groups):
        t = teacher().fit(X[tr], y[tr])
        preds["teacher"][te] = t.predict(X[te])
        y_teach = t.predict(X[tr])                     # distillation targets (teacher labels)
        for d in depths:
            s = DecisionTreeClassifier(max_depth=d, random_state=0).fit(X[tr], y_teach)
            preds[f"student_d{d}"][te] = s.predict(X[te])
    out = {}
    for k, p in preds.items():
        out[k] = {"acc": accuracy_score(y, p), "macro_f1": f1_score(y, p, average="macro")}
    return out, preds, y


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=os.path.join("..", "data", "plaid"))
    ap.add_argument("--fs-amps", type=float, default=30.0)
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--min-houses", type=int, default=3,
                    help="drop appliance types seen in fewer houses (cannot be group-split)")
    ap.add_argument("--years", default="2014,2017", help="PLAID collections to use")
    ap.add_argument("--out", default=os.path.join("..", "results", "plaid"))
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    records = plaid_loader.load(args.data, years=tuple(args.years.split(",")))
    df = build_dataset(records, args.fs_amps)
    houses_per_type = df.groupby("label")["house"].nunique()
    keep = houses_per_type[houses_per_type >= args.min_houses].index
    df = df[df["label"].isin(keep)].reset_index(drop=True)
    print(f"windows: {len(df)}  records: {df['record'].nunique()}  houses: {df['house'].nunique()}"
          f"  classes: {df['label'].nunique()}  clipped windows: {int(df['clipped'].sum())}")
    print(df.groupby("label").agg(windows=("record", "size"), records=("record", "nunique"),
                                  houses=("house", "nunique")).to_string())

    depths = [2, 3, 4, 5, 6, 8, 10, 12]
    summary = {"fs_amps": args.fs_amps, "folds": args.folds, "n_windows": int(len(df)),
               "n_houses": int(df["house"].nunique()), "classes": sorted(df["label"].unique())}
    for name, feats in (("2 features (RMS, crest)", fp.FEATURES_2),
                        ("5 features (+H1, H3, H5)", fp.FEATURES_5)):
        out, preds, y = evaluate(df, feats, depths, args.folds)
        summary[name] = out
        print(f"\n== {name}  (house-grouped {args.folds}-fold CV)")
        for k, v in out.items():
            print(f"  {k:12s} acc {v['acc']*100:5.1f}%   macro-F1 {v['macro_f1']*100:5.1f}%")
        labels = sorted(df["label"].unique())
        cm = confusion_matrix(y, preds["teacher"], labels=labels)
        pd.DataFrame(cm, index=labels, columns=labels).to_csv(
            os.path.join(args.out, f"confusion_teacher_{len(feats)}f_{args.years.replace(',', '-')}.csv"))
    tag = f"fs{int(args.fs_amps)}A_{args.years.replace(',', '-')}"
    with open(os.path.join(args.out, f"summary_{tag}.json"), "w") as f:
        json.dump(summary, f, indent=2)
    df.to_csv(os.path.join(args.out, f"features_{tag}.csv.gz"), index=False)
    print(f"\nsaved results to {os.path.abspath(args.out)}")


if __name__ == "__main__":
    main()
