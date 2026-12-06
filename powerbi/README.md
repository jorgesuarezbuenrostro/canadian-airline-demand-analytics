# Power BI report

[Download the original Power BI file](canadian_airline_demand.pbix) and open it in Power BI Desktop.

The report contains six pages.

| Page | Purpose | Preview |
| --- | --- | --- |
| Demand–Supply | Passenger traffic and available capacity | [View](../assets/dashboard-demand-supply.jpg) |
| Main Indicators | Operating and commercial indicators | [View](../assets/dashboard-main.jpg) |
| External Factors | GDP, seasonality and industry context | [View](../assets/dashboard-external-factors.jpg) |
| Operating Indicators | Fuel, hours flown and capacity measures | [View](../assets/dashboard-operating-indicators.jpg) |
| Price Elasticity | Fare sensitivity and modeled commercial outcomes | [View](../assets/dashboard-price-sensitivity.jpg) |
| Income Elasticity | GDP sensitivity scenarios | [View](../assets/dashboard-gdp-sensitivity.jpg) |

## Pricing scenarios

![Original fare sensitivity page](../assets/dashboard-price-sensitivity.jpg)

The dashboard uses the original log-log OLS equation. Its scenario values express possible changes under the stated inputs. They are separate from the SARIMAX specification and the later notebook holdout diagnostic.

## Economic scenarios

![Original GDP sensitivity page](../assets/dashboard-gdp-sensitivity.jpg)

The modeling response is passenger-kilometres. Converting percentage traffic changes into passenger-count changes assumes stable average trip distance. See [methodology and interpretation](../docs/methodology.md) for the scenario assumptions and source-vintage details.

The file contains the original academic snapshot. A refresh may require remapping local source paths in Power BI Desktop. Its native refresh and measure calculations have not been validated in Power BI Desktop during this portfolio preparation.
