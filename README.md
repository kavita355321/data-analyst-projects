# Data Analytics Project Portfolio

[![Portfolio validation](https://github.com/kavita355321/data-analyst-projects/actions/workflows/quality.yml/badge.svg)](https://github.com/kavita355321/data-analyst-projects/actions/workflows/quality.yml)

A focused collection of reproducible analytics projects demonstrating how I turn raw data into validated analysis, clear visual communication and decision-ready insights.

I am seeking graduate and junior opportunities in data analytics, business intelligence and insights in the UK. This index includes only completed public work; each project repository contains its own data notes, methodology, results, limitations and reproducibility checks.

## Featured projects

| Project | Business question | Evidence of work | Main tools |
|---|---|---|---|
| [London Retail Location Intelligence](https://github.com/kavita355321/london-retail-location-intelligence) · [Live dashboard](https://kavita355321.github.io/london-retail-location-intelligence/) | Where should a convenience retailer open its next London store? | Combined four official sources, ranked 32 boroughs and stress-tested the recommendation across 5,000 weighting combinations | Python, SQL, SQLite, JavaScript, sensitivity analysis |
| [Blinkit Sales Analytics](https://github.com/kavita355321/blinkit-sales-analytics) | Which products and outlet characteristics drive retail sales performance? | End-to-end cleaning, KPI analysis, SQL queries, Power BI dashboard and automated tests | Python, PostgreSQL, Power BI, Pandas, Pytest |
| [Global Public Health Equity](https://github.com/kavita355321/Public-Health-Data-Analysis) | How do vaccination coverage, health expenditure and reported mortality differ across countries and income groups? | Multi-source data validation, country-year analysis, statistical summaries and portfolio-ready visualisations | Python, Pandas, World Bank, OWID, Pytest |
| [Stock Time-Series Analysis](https://github.com/kavita355321/stock-analysis) | Does an ARIMA forecast improve on a simple naïve baseline? | Chronological validation, baseline comparison, MAE/RMSE evaluation and reproducible outputs | Python, Pandas, Statsmodels, Matplotlib, Pytest |

## Skills demonstrated

| Capability | Portfolio evidence |
|---|---|
| Data preparation | Missing-value checks, type validation, cleaning rules and documented transformations |
| SQL and business analysis | KPI design, grouped analysis and stakeholder-focused business questions |
| Visualisation and BI | Power BI dashboards and explanatory Python charts |
| Statistical analysis | Distribution summaries, time-series modelling and honest model evaluation |
| Decision analytics | Weighted scoring, scenario comparison and Monte Carlo rank-stability testing |
| Reproducibility | Clear repository structure, documented setup, automated tests and saved outputs |
| Communication | Concise findings, limitations and recommendations written for non-technical readers |

## Analytical workflow

1. Define the decision, stakeholder and success measure.
2. Source and document the data.
3. Clean, validate and transform it reproducibly.
4. Explore patterns and test relevant assumptions.
5. Evaluate results against appropriate comparisons or baselines.
6. Communicate findings through concise visuals and recommendations.
7. Document limitations and sensible next steps.

## Repository contents

- `data-projects.json` is a machine-readable catalogue that can later power the data-project section of a portfolio website.
- `scripts/validate_portfolio.py` validates required fields, project order and public GitHub links.
- `tests/test_portfolio.py` protects the catalogue from duplicate or incomplete entries.
- `.github/workflows/quality.yml` runs the validation automatically on GitHub.

## Run the checks

```bash
python scripts/validate_portfolio.py
python -m unittest discover -s tests -v
```

No third-party Python packages are required.

## Contact

- [GitHub](https://github.com/kavita355321)
- [LinkedIn](https://www.linkedin.com/in/kavita6)

---
