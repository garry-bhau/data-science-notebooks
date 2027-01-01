# How much pollution does Diwali actually cause?

A data science notebook in Python. Read `diwali_air_pollution.ipynb`; it already contains all results and charts.

To run it again (about 1 to 2 minutes, runs on a machine with 8 GB of memory):

    pip install pandas numpy scipy scikit-learn matplotlib pyarrow jupyter
    jupyter notebook diwali_air_pollution.ipynb

Keep the `data` folder next to the notebook.

- `data/diwali_season_hourly.parquet`: hourly readings, 15 September to 15 December, 2017 to 2026
- `prepare_data.py`: how that file was made from the full public dataset. You don't need to run it.

**Data:** Central Pollution Control Board (CPCB) monitors, compiled at https://github.com/Vonter/india-cpcb-aqi.
The data file is an adapted version of that database and is shared under the same licence, the Open Database License (ODbL) 1.0:
https://opendatacommons.org/licenses/odbl/1-0/ . Some contents are under copyright by CPCB.
