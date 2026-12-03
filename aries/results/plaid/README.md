# PLAID validation of the ARIES NILM pipeline

Run: `cd aries/python && python plaid_pipeline.py --data ../data/plaid [--years 2017]`
(PLAID 2017 zip from CMU KiltHub, file `6170903.zip`, in `aries/data/plaid/`, not in git.)

## Setup
- 1,793 single-appliance records, 11 types, 64 houses (PLAID 2014 + 2017 collections), 60 Hz.
- Current resampled 30 kHz -> 2.4 kHz (40 samples/cycle), 400-sample windows = 10 cycles,
  so Goertzel bins 10/30/50 = H1/H3/H5 exactly as on ARIES at 50 Hz / 2 kHz.
- Front end emulated as one fixed gain: +/-30 A peak = +/-2047 counts (12-bit); 44 of 7,171
  windows clip (large heaters/hairdryers).
- Features from the bit-exact fixed-point model (`fixed_point_features.py`).
- Last 4 windows of each record (steady state after switch-on).
- 5-fold cross-validation **grouped by house**: no house is in both train and test.
- Teacher: soft-voting GradientBoosting + ExtraTrees. Student: depth-limited decision tree
  trained on the teacher's labels.

## Results (all 64 houses, house-grouped 5-fold CV)

| Model | RMS + crest: acc / macro-F1 | + H1, H3, H5: acc / macro-F1 |
|---|---|---|
| Teacher ensemble | 57.6% / 52.1% | **69.2% / 63.2%** |
| Student tree, depth 4 | 48.2% / 33.7% | 60.1% / 46.4% |
| Student tree, depth 6 | 53.0% / 42.0% | 62.0% / 53.3% |
| Student tree, depth 8 | 55.5% / 47.0% | 63.3% / 57.7% |
| Student tree, depth 12 | 53.8% / 46.7% | 64.5% / 58.5% |

Teacher recall per class, 2 -> 5 features: Hairdryer 49 -> 83%, Vacuum 33 -> 65%,
Air Conditioner 31 -> 51%, Incandescent bulb 45 -> 63%, Fan 53 -> 60%, Fridge 39 -> 47%,
Microwave 89 -> 94%, Laptop 81 -> 85%, CFL 86 -> 83%, Washing Machine 46 -> 47%, Heater 18 -> 14%.

2017 collection only (719 records, 9 houses): teacher 53.5% -> 57.1%; depth-12 student
53.4% -> 57.5%. With only 9 houses each fold sees fewer homes, so generalisation is harder.

## What it shows
- **Harmonic features help on public data**: +11.6 points for the teacher and +8 to +11 points
  for the trees, over 11 appliance types in unseen houses.
- **Distillation works**: the depth-12 tree is within 4.7 points of the teacher (5-point
  target met); depth 8 is within 5.9.
- **Current-only limit**: resistive loads (heater, hairdryer, incandescent bulb) have the same
  waveform shape and differ mostly in power, so the heater is rarely recognised. A voltage
  channel (real power, phase-referenced harmonics) is the clear next feature.
- These are steady-state, single-appliance, current-only results with a house-level split.
  Published PLAID results that use voltage-current (V-I) trajectories are not directly comparable.
