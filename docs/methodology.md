# Methodology and interpretation

## Study design

This repository integrates two May–June 2025 team assignments at the University of Niagara Falls Canada. Case Study II supplied the PESTEL framing, operating-indicator exploration and Power BI scenario dashboard. Predictive Analytics developed the OLS and time-series demand models.

The observational sample contains 123 monthly records from January 2015 to March 2025. The modeled response is passenger traffic measured in passenger-kilometres. GDP, an operating-revenue yield proxy and a peak-month indicator are explanatory variables.

## Data provenance

The original `academic_model_inputs.xlsx` is retained as the modeling source. It is converted to `data/processed/demand_model.csv` by notebook 01. This preserves the original 2025 observations and avoids mixing later revisions into the regression.

The operational CSV was retrieved from Statistics Canada on 6 December 2026 and restricted to the study period. It restores the source series used for the PESTEL exploration. Compared with the original model input, the retrieved passenger-kilometre series differs only in March 2025, by 106 thousand passenger-kilometres. The revision is recorded in `results/source_revision_check.csv`.

The primary sources cited by the original coursework are Statistics Canada [Table 23-10-0079-01](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2310007901) and [Table 36-10-0434-01](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=3610043401). GDP uses the original workbook values. Its full source-selection and vintage metadata are not embedded in that workbook.

## OLS specification

The baseline model estimates traffic in levels. The log-log model estimates

```text
log(RPKs) = intercept + beta_gdp × log(GDP)
            + beta_yield × log(yield_proxy) + beta_peak × holiday_peak + error
```

The estimated continuous-variable coefficients are conditional elasticities within the specification. The peak-month percentage effect is `100 × (exp(beta_peak) − 1)`. The original log coefficient of about 0.1618 corresponds to approximately 17.6%, rather than exactly 16%.

The model is fitted on the complete historical sample. Its adjusted R² measures fit to log traffic in that sample. It is distinct from out-of-sample forecast error. Residual diagnostics are included because the original OLS residuals exhibit time dependence.

Fitted log traffic is exponentiated for the historical plots. These values are not adjusted for log retransformation bias.

## Time-series specifications

The original study explored ARIMA(2,1,1), SARIMAX(2,1,1) with GDP and yield, and SARIMAX(2,1,1) with GDP, yield and the peak-month indicator. The SARIMAX engine is used without additional seasonal ARIMA terms. Calendar seasonality enters through the indicator.

The portfolio notebooks define each result object before use and apply the inverse log transformation when displaying fitted traffic. The initial state-space initialization interval is excluded from the historical comparison chart and identified in the notebook.

Likelihood settings and model constraints are shown explicitly. Fit information criteria are recorded for inspection. They should be interpreted with those settings in mind.

## Conditional holdout extension

A December 2026 portfolio extension fits each specification through March 2024 and evaluates forecasts over April 2024–March 2025. It adds a seasonal-naive reference using the corresponding month in the preceding year. Parameters are estimated using the training sample only.

SARIMAX receives the actual GDP and yield values from the test period. Consequently, this diagnostic is conditional on observed future explanatory variables. A fully prospective forecast would need separate GDP and yield forecasts or explicit input scenarios.

MAE, RMSE and MAPE are reported on the common test period. A single holdout does not establish performance across multiple future market regimes. Model convergence is recorded for the full-sample fits.

The [statsmodels forecasting guide](https://www.statsmodels.org/stable/examples/notebooks/generated/statespace_forecasting.html) explains out-of-sample forecasts and recursive evaluation.

## Power BI scenario interpretation

The six-page Power BI snapshot uses the original OLS equation. Its price scenarios use an estimated yield coefficient near −2.76. The later SARIMAX study has a different yield coefficient near −1.17. Each coefficient belongs to its own specification.

The displayed changes in passengers, market value and load factor are scenario outputs. They do not represent revenue or traffic changes achieved by an airline. Translating passenger-kilometre changes into passenger-count changes assumes a stable average trip distance. Relating a fare change to a yield change also requires a proportional-change assumption.

The original `.pbix` and report captures are retained as an academic snapshot. Notebook corrections and the new holdout exercise are documented in this repository separately from that snapshot. Refreshing the Power BI model may require remapping its original local data-source paths in Power BI Desktop.

## Interpretation limits and documentation corrections

- The yield proxy is total operating revenue divided by passenger-kilometres. The formula printed in the original predictive report is inverted. The Excel input values follow revenue divided by traffic.
- Operating revenue includes more than passenger ticket revenue, so the proxy is not a pure fare measure.
- Yield contains traffic in its denominator and is jointly determined with demand. The fitted relationships should be interpreted as associations within an observational model.
- The original dashboard report describes a causal relationship. The observational design does not separately identify causal effects of fares, GDP, policy or technology.
- GDP and the peak-month indicator represent specific economic and calendar inputs. Political, environmental and legal factors are contextual rather than separately estimated regression effects.
- COVID-19 produces a major structural break. Full-sample coefficients may depend on that episode and should be checked across periods before operational use.
- The original STL exhibit was a separate contextual comparison. The regressions in these notebooks use the supplied raw monthly traffic series with a peak-month indicator.

The archived course reports preserve the original academic narrative. Student numbers have been removed from the public copies, and team names remain credited.
