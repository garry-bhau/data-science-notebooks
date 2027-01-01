# Data science notebooks

Four questions answered with real public data. Each folder has a finished notebook with its results and charts, the data, and its own README with run instructions and data credits.

| Project | Question | Main finding | Methods |
|---|---|---|---|
| [NYC restaurant grades](nyc_restaurant_grade_nudging) | Do health inspectors nudge restaurants into an A? | 4,812 first inspections scored 13 (an A), but only 214 scored 14 | Statistical inference |
| [Diwali air pollution](diwali_air_pollution) | How much pollution does Diwali itself cause? | PM2.5 on Diwali night is 2.4 times its no-festival level (95% CI 2.2 to 2.7) | Causal inference |
| [IPL death overs](ipl_clutch_or_lucky) | Who is really clutch, and who is lucky? | AB de Villiers is clearly the best; none of 634 batters can be shown to score faster under pressure | Bayesian models |
| [Car insurance pricing](car_insurance_fair_pricing) | Can risk be priced fairly? | The strongest predictor, the no-claims score, almost certainly leaks the answer | Risk modelling, leakage testing |

The data files have different licences. See each project's README before reusing them.

`pip install -r requirements.txt` installs everything that the four notebooks need.

Built with AI assistance (Claude).
