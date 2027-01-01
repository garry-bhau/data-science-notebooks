# Can you price car insurance risk fairly?

A data science notebook in Python. Read `car_insurance_fair_pricing.ipynb`; it already contains all results and charts.

To run it again (about 2 to 4 minutes):

    pip install pandas numpy scikit-learn lightgbm matplotlib pyarrow jupyter
    jupyter notebook car_insurance_fair_pricing.ipynb

Keep the `data` folder next to the notebook.

- `data/freMTPL2freq.parquet`, `data/freMTPL2sev.parquet`: policies and claims
- `prepare_data.py`: how those files were made. You don't need to run it.

**Data:** freMTPL2freq and freMTPL2sev from CASdatasets 1.2-1 by Christophe Dutang and Arthur Charpentier
(https://github.com/dutangc/CASdatasets), licensed under GPL (>= 2). The files are unchanged apart from the file format.

**Prior work:** https://github.com/leo-yuu32/Insurance-Pricing-Frequency-Severity-Modelling had already concluded that the
no-claims score was probably leaked. This notebook adds a direct test by following drivers across years.
