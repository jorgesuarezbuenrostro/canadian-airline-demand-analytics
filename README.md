# Canadian Airline Demand Analytics

**PESTEL, econometrics, time series and Power BI**

An integrated study of Canadian air travel that connects industry context, passenger-demand modeling and commercial scenario planning. Developed through two graduate team projects at the University of Niagara Falls Canada in 2025 and prepared as a reproducible portfolio in December 2026.

**123 monthly observations · January 2015–March 2025 · Python · Statistics Canada · Power BI**

![Canadian airline demand and seat capacity](assets/demand-and-capacity.png)

## Business question

How does Canadian airline traffic vary with economic activity, the price environment and peak travel periods, and what do those relationships imply for pricing and capacity scenarios?

The analysis combines an economist's demand framework with airline commercial planning experience. PESTEL frames the external environment. Regression quantifies conditional relationships. Time-series diagnostics test the model structure. Power BI makes the scenario implications visible.

## Explore the work

| Analysis | Evidence | Business application |
| --- | --- | --- |
| [Industry context and data](notebooks/01_industry_context_and_data.ipynb) | PESTEL framing, operating indicators, seasonality and source checks | Identify external pressures and choose relevant inputs |
| [Demand and price elasticity](notebooks/02_demand_elasticity_ols.ipynb) | OLS specifications, coefficient estimates and residual diagnostics | Evaluate demand sensitivity within the model |
| [Time-series models](notebooks/03_time_series_models.ipynb) | ARIMA, SARIMAX and a conditional 12-month holdout | Compare model behavior against a seasonal reference |
| [Power BI scenarios](powerbi/README.md) | Six report pages with fare and GDP scenarios | Explore modeled passenger, revenue and capacity implications |

## Findings

| Result | Interpretation |
| --- | --- |
| **85.4% adjusted R²** | Historical fit of the log-log OLS specification on its estimation sample |
| **−2.76 yield coefficient** | Conditional price-proxy elasticity in OLS |
| **+3.69 GDP coefficient** | Conditional economic-activity elasticity in OLS |
| **+17.6% peak-month effect** | Model-implied association for March, July, August and December |

![OLS fitted traffic compared with observed traffic](assets/ols-historical-fit.png)

The OLS residual diagnostics motivate the time-series extension. The SARIMAX specification with GDP, yield and peak months reproduces the academic report's estimates, including a yield coefficient near −1.17. The [saved results](results/) make the underlying figures inspectable.

## Power BI scenario example

![Original Power BI fare sensitivity scenario](assets/dashboard-price-sensitivity.jpg)

The dashboard translates the original OLS equation into fare and GDP scenarios, with modeled passenger volumes, market value and load factor. These values are scenario outputs. The original Power BI snapshot and the later time-series validation are documented as separate analytical components.

[Explore all six dashboard pages](powerbi/README.md) · [Download the Power BI file](powerbi/canadian_airline_demand.pbix)

## Forecast evaluation added for the portfolio

The final 12 months, April 2024–March 2025, are held out from parameter estimation. SARIMAX receives the observed GDP and yield values for those months, so the exercise is a retrospective conditional forecast check.

| Model | RMSE, billions of passenger-km | MAPE |
| --- | --- | --- |
| Seasonal-naive reference | **1.47** | **6.63%** |
| SARIMAX with peak months | 1.98 | 7.64% |
| ARIMA | 2.14 | 8.55% |
| SARIMAX with GDP and yield | 3.45 | 15.64% |

The seasonal-naive reference has the lowest error on this split. The comparison makes the limits of the more complex models visible and gives the next modeling iteration a measurable benchmark.

![Conditional forecasts on the held-out months](assets/conditional-holdout.png)

## Reproduce the Python analysis

Use Python 3.12. From the repository folder, create and activate a virtual environment.

```bash
python -m venv .venv
```

On Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

On macOS or Linux

```bash
source .venv/bin/activate
```

Install the dependencies and execute the notebooks in order.

```bash
python -m pip install -r requirements.txt
python scripts/run_notebooks.py
```

Each notebook runs in a fresh Python process and IPython kernel. The command refreshes notebook outputs, charts and result tables. The supplied data snapshots allow analysis without a new data download. You can also open the notebooks in VS Code or Jupyter using the same environment.

Open the `.pbix` separately in Power BI Desktop. Refreshing its original local-source connections may require remapping paths.

## Interpretation and academic origin

This is an aggregate observational study. The yield proxy uses operating revenue per passenger-kilometre and is jointly determined with traffic. The pandemic creates a structural break, and the holdout covers one period. The [methodology notes](docs/methodology.md) explain those limits, data vintages and corrections to the original report wording.

The [course reports](reports/README.md) preserve the original PESTEL, dashboard and predictive-analytics submissions. The [contributor notes](docs/contributors.md) credit both teams and identify the December 2026 portfolio extensions and AI-assisted preparation.

**Portfolio owner — Jorge Suárez**

Economics, airline commercial planning, revenue management and data analytics.

[LinkedIn](https://www.linkedin.com/in/jorgesuarez-data-analytics-scientist/) · [GitHub](https://github.com/jorgesuarezbuenrostro)
