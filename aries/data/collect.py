"""NILM data collector for the ARIES v3 logger sketch.

Usage: python collect.py COM6 [COMBINATION ...]
Expects serial lines: idx,avg,min,max,pp,rms,dur_us,late   (ADC counts)
"""
import csv
import json
import os
import statistics
import sys
import threading
import time
from datetime import datetime

import serial  # pip install pyserial

# ---- config ----
PORT = sys.argv[1] if len(sys.argv) > 1 else "COM6"
BAUD = 115200
RECORD_SECONDS = 120
TRANSITION_SECONDS = 20
ALL_COMBINATIONS = [
    "NO_LOAD", "BULB", "CHARGER", "IRON",
    "BULB+IRON", "CHARGER+IRON", "BULB+CHARGER+IRON", "BULB+CHARGER",
]
# Optional: python collect.py COM14 BULB+CHARGER+IRON BULB+CHARGER   (record only these, in this order)
COMBINATIONS = sys.argv[2:] if len(sys.argv) > 2 else ALL_COMBINATIONS
_unknown = [c for c in COMBINATIONS if c not in ALL_COMBINATIONS]
if _unknown:
    sys.exit(f"Unknown combination(s): {_unknown}\nValid: {ALL_COMBINATIONS}")
FILE_IDX = [ALL_COMBINATIONS.index(c) for c in COMBINATIONS]  # keep original numbering in file names
LSB_V = 0.002  # volts per ADC count (provisional; calibrate later)
# ----------------

COLS = ["combo", "idx", "pc_time_iso", "t_rel_s", "avg", "min", "max", "pp", "rms",
        "dur_us", "late", "avg_v", "min_v", "max_v", "pp_v", "rms_v"]
SHORT, LONG = 150, 800

try:
    import winsound

    def beep(ms):
        winsound.Beep(1000, ms)
except ImportError:
    def beep(ms):
        print("\a", end="", flush=True)
        time.sleep(ms / 1000)


def build_events(t0):
    """Events as (time, [beep ms...], message, inline). t0 = start of the first transition."""
    n, R, T = len(COMBINATIONS), RECORD_SECONDS, TRANSITION_SECONDS
    ev = [(t0, [SHORT, SHORT], f"\nSET NOW: {COMBINATIONS[0]}", False)]

    def countdown(ts, nxt):
        for s in range(1, T):
            ev.append((ts + s, [], f"\r   next: {nxt}  starts in {T - s:>2}s ", True))

    countdown(t0, COMBINATIONS[0])
    for i, name in enumerate(COMBINATIONS):
        rs = t0 + T + i * (R + T)
        re_ = rs + R
        ev.append((rs, [LONG], f"\n>>> RECORDING {i + 1}/{n}: {name}", False))
        if i + 1 < n:
            ev.append((re_, [SHORT, SHORT], f"\n--- done {name}\nSET NOW: {COMBINATIONS[i + 1]}", False))
            countdown(re_, COMBINATIONS[i + 1])
        else:
            ev.append((re_, [LONG, SHORT, SHORT], f"\n--- done {name}\nALL DONE", False))
    return sorted(ev, key=lambda e: e[0])


def beeper(events, stop):
    for t, beeps, msg, inline in events:
        while not stop.is_set() and time.monotonic() < t:
            time.sleep(min(0.02, max(0.0, t - time.monotonic())))
        if stop.is_set():
            return
        if msg:
            print(msg, end="" if inline else "\n", flush=True)
        for k, ms in enumerate(beeps):
            beep(ms)
            if k + 1 < len(beeps):
                time.sleep(0.15)


def parse(line):
    p = line.strip().split(",")
    if len(p) != 8:
        return None
    try:
        idx = int(p[0])
        avg, mn, mx, pp, rms = (float(x) for x in p[1:6])
        dur, late = int(p[6]), int(p[7])
    except ValueError:
        return None
    return idx, avg, mn, mx, pp, rms, dur, late


def main():
    n, R, T = len(COMBINATIONS), RECORD_SECONDS, TRANSITION_SECONDS
    total = T + n * R + (n - 1) * T
    print(f"{n} combos: {', '.join(COMBINATIONS)}\nTotal ~{total / 60:.1f} min ({total}s)")

    try:
        ser = serial.Serial(PORT, BAUD, timeout=0.05)
    except serial.SerialException as e:
        print(f"\nCannot open {PORT}: {e}")
        print("Close the Serial Monitor / other serial programs, check the port with:")
        print("  python -m serial.tools.list_ports")
        sys.exit(1)
    ser.reset_input_buffer()

    session = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_dir = os.path.join("data", session)
    os.makedirs(out_dir)

    t0 = time.monotonic()
    with open(os.path.join(out_dir, "session.json"), "w") as f:
        json.dump({"port": PORT, "baud": BAUD, "record_s": R, "transition_s": T,
                   "combos": COMBINATIONS, "lsb_v": LSB_V,
                   "start": datetime.now().isoformat()}, f, indent=2)

    files = [open(os.path.join(out_dir, f"{FILE_IDX[i]}_{c}.csv"), "w", newline="")
             for i, c in enumerate(COMBINATIONS)]
    writers = [csv.writer(f) for f in files]
    for w in writers:
        w.writerow(COLS)
    rows = [0] * n
    bad = [0] * n
    late_windows = [0] * n

    stop = threading.Event()
    th = threading.Thread(target=beeper, args=(build_events(t0), stop), daemon=True)
    th.start()

    t_end = t0 + total
    current = None
    try:
        while time.monotonic() < t_end:
            raw = ser.readline()
            rel = time.monotonic() - t0 - T          # time since first recording started
            if rel < 0:
                continue                              # initial transition: discard
            i = int(rel // (R + T))
            within = rel - i * (R + T)
            if i >= n or within >= R:
                continue                              # transition: discard
            current = i
            if not raw:
                continue
            r = parse(raw.decode("ascii", errors="ignore"))
            if r is None:
                if raw.strip() and not raw.startswith(b"idx"):
                    bad[i] += 1
                continue
            idx, avg, mn, mx, pp, rms, dur, late = r
            if late:
                late_windows[i] += 1
            writers[i].writerow([
                COMBINATIONS[i], idx, datetime.now().isoformat(timespec="milliseconds"),
                f"{within:.3f}", avg, mn, mx, pp, rms, dur, late,
                f"{avg * LSB_V:.5f}", f"{mn * LSB_V:.5f}", f"{mx * LSB_V:.5f}",
                f"{pp * LSB_V:.5f}", f"{rms * LSB_V:.6f}"])
            files[i].flush()
            rows[i] += 1
        th.join()
    except serial.SerialException:
        print(f"\nSerial disconnected during combo: {COMBINATIONS[current] if current is not None else 'none'}")
    except KeyboardInterrupt:
        print(f"\nInterrupted during combo: {COMBINATIONS[current] if current is not None else 'none'}")
    finally:
        stop.set()
        for f in files:
            f.close()
        try:
            ser.close()
        except Exception:
            pass
        done = [r for r in rows if r]
        med = statistics.median(done) if done else 0
        print("\nSummary (rows = windows):")
        for i, c in enumerate(COMBINATIONS):
            flag = "  <-- LOW ROW COUNT" if med and rows[i] < 0.8 * med else ""
            print(f"  {c:<20} rows={rows[i]:<5} rate={rows[i] / R:.2f}/s "
                  f"malformed={bad[i]} late_windows={late_windows[i]}{flag}")
        print(f"Saved to {out_dir}")


if __name__ == "__main__":
    main()