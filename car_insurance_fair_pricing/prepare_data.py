"""Rebuilds the two data files from the CASdatasets package (https://github.com/dutangc/CASdatasets).

You do NOT need this to run the notebook: the prepared files are already in data/.
Needs:  pip install rdata pandas pyarrow
Usage:  python prepare_data.py path/to/CASdatasets/data
"""
import sys
import pandas as pd
import rdata

for name in ("freMTPL2freq", "freMTPL2sev"):
    d = rdata.read_rda(f"{sys.argv[1]}/{name}.rda")[name].reset_index(drop=True)
    d["IDpol"] = d.IDpol.astype(str).astype(float).astype("int64")       # some IDs are written like "1e+05"
    for c in d.select_dtypes("category"):
        d[c] = d[c].astype(str)
    d.to_parquet(f"data/{name}.parquet", compression="zstd", index=False)
    print(name, d.shape)
