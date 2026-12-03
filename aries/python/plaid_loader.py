"""
plaid_loader.py
---------------
Reads PLAID 2017 (CMU KiltHub file 6170903.zip) without unpacking it to disk.

Layout of the download:
  6170903.zip
    meta_2014.json   1074 records  (PLAID notes: "some instances are not well calibrated")
    meta_2017.json    719 records  ("all instances are well calibrated")
    2017.zip
      2017/<id>.csv  two columns per row: current (A), voltage (V), 30 kHz, no header

Each record is one appliance switching on ("off-on"), about 2 s long.
House names restart in each collection, so the grouping key is "<year>_<location>".
The parsed currents are cached in plaid_current.npz next to the zip.
"""
import io
import json
import os
import zipfile

import numpy as np


def _meta(outer):
    rows = []
    for year in ("2014", "2017"):
        for m in json.loads(outer.read(f"meta_{year}.json")):
            a = m["meta"]["appliance"]
            rows.append({"id": str(m["id"]), "year": year,
                         "house": f"{year}_{m['meta']['location']}",
                         "label": a["type"].strip(), "load": a.get("load", ""),
                         "wattage": a.get("wattage", "")})
    return rows


def load(data_dir, years=("2014", "2017")):
    """Return a list of dicts: id, year, house, label, current (float32 array, amps)."""
    zpath = os.path.join(data_dir, "6170903.zip")
    cache = os.path.join(data_dir, "plaid_current.npz")
    with zipfile.ZipFile(zpath) as outer:
        meta = _meta(outer)
        if os.path.exists(cache):
            c = np.load(cache, allow_pickle=False)
            currents = {k: c[k] for k in c.files}
        else:
            inner = zipfile.ZipFile(io.BytesIO(outer.read("2017.zip")))
            currents = {}
            for i, m in enumerate(meta):
                raw = inner.read(f"2017/{m['id']}.csv")
                arr = np.loadtxt(io.BytesIO(raw), delimiter=",", dtype=np.float32, usecols=0)
                currents[m["id"]] = arr
                if (i + 1) % 200 == 0:
                    print(f"  parsed {i + 1}/{len(meta)} records")
            np.savez_compressed(cache, **currents)
    out = []
    for m in meta:
        if m["year"] in years and m["id"] in currents:
            out.append({**m, "current": currents[m["id"]]})
    return out


if __name__ == "__main__":
    import sys
    recs = load(sys.argv[1] if len(sys.argv) > 1 else os.path.join("..", "data", "plaid"))
    from collections import Counter
    print(len(recs), "records")
    for k, v in Counter(r["label"] for r in recs).most_common():
        print(f"  {k:35s} {v}")
