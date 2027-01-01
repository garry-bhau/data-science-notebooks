# Who is really clutch in the IPL, and who is just lucky?

A data science notebook in Python. Read `ipl_clutch_or_lucky.ipynb`; it already contains all results and charts.

To run it again (slow: the Bayesian models are refitted several times. It took 10 to 15 minutes where it was made, but on a
Windows laptop the first model alone had not finished after 40 minutes):

    pip install pandas numpy scipy scikit-learn matplotlib pyarrow jax numpyro jupyter
    jupyter notebook ipl_clutch_or_lucky.ipynb

Keep the `data` folder next to the notebook.

- `data/ipl_balls.parquet`: every IPL delivery, 2008 to 2026
- `prepare_data.py`: how that file was made from Cricsheet's match files. You don't need to run it.

**Data:** Cricsheet (https://cricsheet.org), Open Data Commons Attribution License.
Match files taken from the public copy at https://github.com/ritesh-ojha/IPL-DATASET, dated 2 June 2026.
