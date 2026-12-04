---
title: "08 Pandas: working with data"
---

# Pandas: working with data

Load, clean, and analyze real data: USGS discharge measurements, a year of 15-minute gage data, and more than a century of annual peak flows for the New River at Radford, VA.

## Learning goals

- Read CSV and USGS tab-separated files into a DataFrame, and inspect them
- Select, rename, add, filter, and sort columns and rows
- Work with dates: parse them, use them as an index, and select by date
- Summarize data with `groupby` and time series with `resample`
- Compute how often a threshold is exceeded, and make a flow duration curve
- Read data documentation, such as USGS qualification codes and water years

## Notebooks

Work through these in order.

| Notebook (worked version) | Student version (with blanks) |
|---|---|
| [DataFrames: tables of data](completed/01_dataframes.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/08-pandas/notebooks/01_dataframes.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/08-pandas/notebooks/01_dataframes.ipynb) |
| [Time series: 15-minute gage data](completed/02_time_series_15min.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/08-pandas/notebooks/02_time_series_15min.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/08-pandas/notebooks/02_time_series_15min.ipynb) |
| [Annual peak flows](completed/03_annual_peaks.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/08-pandas/notebooks/03_annual_peaks.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/08-pandas/notebooks/03_annual_peaks.ipynb) |

If you downloaded the whole repository, the student versions are in this module's `notebooks/` folder. The notebooks download their data from GitHub automatically if they cannot find the `data/` folder, for example on Colab.

Then read [Getting USGS data](notes/01-getting-usgs-data.md) to download data for any gage yourself.

## Data

All files are in this module's [`data/` folder](https://github.com/FluidSedDynamics/getting-started-with-python/tree/main/08-pandas/data) and come from the USGS gage **03171000, New River at Radford, VA**:

| File | Contents |
|---|---|
| `radford_field_measurements.csv` | 512 discharge measurements by USGS field crews, 1939–2022 |
| `radford_15min_2021-2022.csv` | stage and discharge every 15 minutes, 24 June 2021 to 24 June 2022 |
| `radford_annual_peaks.txt` | annual peak discharge and stage, 1878 and 1896–2021, in the USGS tab-separated format |

## Coming from Excel?

| Excel | pandas |
|---|---|
| a sheet | a DataFrame |
| a column of a sheet | a Series, `df['name']` |
| a formula filled down a column | `df['new'] = df['a'] * df['b']` |
| filter | `df[df['Q'] > 100]` |
| sort | `df.sort_values('Q')` |
| pivot table | `df.groupby('year')['Q'].mean()` |

The big advantage over Excel: every step is written down in code, so you can rerun the whole analysis on next year's data, or check exactly what was done.

## Further reading

- [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
- [pandas: time series and date functionality](https://pandas.pydata.org/docs/user_guide/timeseries.html)
- [A gentle visual intro to data analysis with pandas](https://jalammar.github.io/gentle-visual-intro-to-data-analysis-python-pandas/)
