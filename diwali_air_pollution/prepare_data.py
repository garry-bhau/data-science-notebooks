"""Rebuilds data/diwali_season_hourly.parquet from the full public dataset (1.1 GB download).

You do NOT need this to run the notebook: the prepared file is already in data/.
Source: https://github.com/Vonter/india-cpcb-aqi  (file cpcb-hourly-air-quality.parquet, latest release)
Usage:  python prepare_data.py cpcb-hourly-air-quality.parquet
"""
import sys
import pandas as pd
import pyarrow.parquet as pq

COLS = {"Station ID": "station", "State": "state", "City": "city", "Timestamp": "ts",
        "PM2.5 (µg/m³)": "pm25", "NO2 (µg/m³)": "no2", "SO2 (µg/m³)": "so2", "CO (mg/m³)": "co",
        "AT (°C)": "temp", "RH (%)": "rh", "WS (m/s)": "wind"}
NUM = list(COLS.values())[4:]

src, parts = pq.ParquetFile(sys.argv[1]), []
for g in range(src.num_row_groups):
    d = src.read_row_group(g, columns=list(COLS)).to_pandas().rename(columns=COLS)
    d["ts"] = d.ts.dt.tz_localize(None)                      # keep the clock time exactly as published
    md = d.ts.dt.strftime("%m%d")
    parts.append(d[(d.ts.dt.year >= 2017) & md.between("0915", "1215")])
d = pd.concat(parts, ignore_index=True)
has_pm = d.groupby(["station", d.ts.dt.year]).pm25.transform("count") > 0
d = d[has_pm].sort_values(["station", "ts"]).reset_index(drop=True)
# Rounding keeps the file small and is far finer than the sensors' own accuracy
d[NUM] = d[NUM].astype("float32").round({"pm25": 0, "no2": 0, "so2": 0, "co": 1, "temp": 0, "rh": 0, "wind": 1})
for c in ["station", "state", "city"]:
    d[c] = d[c].astype("category")
d.to_parquet("data/diwali_season_hourly.parquet", compression="zstd", compression_level=19, index=False,
             row_group_size=2_000_000, column_encoding={"ts": "DELTA_BINARY_PACKED"}, use_dictionary=["station", "state", "city"] + NUM)
print(d.shape)
