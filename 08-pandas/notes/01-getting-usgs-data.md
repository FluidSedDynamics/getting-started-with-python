---
title: Getting USGS data
---

The data in this module came from the U.S. Geological Survey (USGS), which runs thousands of stream gages across the United States. Its data are free and in the public domain. Here is how to get data for any gage.

## Find a gage

Search the [USGS Water Data for the Nation](https://waterdata.usgs.gov/) site by place name or river, or browse the map. Each gage has a **monitoring location page** with its eight-digit (or longer) site number. For example, the New River at Radford is [03171000](https://waterdata.usgs.gov/monitoring-location/03171000/).

The kinds of data you will use most:

| Data | What it is | Used in |
|---|---|---|
| **Instantaneous values** | stage and discharge every 5 to 60 minutes (usually 15) | [Time series notebook](../completed/02_time_series_15min.ipynb) |
| **Daily values** | daily mean discharge, often going back decades | long-term flow statistics |
| **Peak streamflow** | the largest discharge in each water year | [Annual peaks notebook](../completed/03_annual_peaks.ipynb), flood frequency |
| **Field measurements** | discharge measured by USGS crews, with the stage at the time | [DataFrames notebook](../completed/01_dataframes.ipynb), rating curves |

## Download by hand

On a monitoring location page you can pick a data type and a time period and download the data as a file. Downloaded files are usually tab-separated text with `#` comment lines at the top, the format read in the [annual peaks notebook](../completed/03_annual_peaks.ipynb):

```python
df = pd.read_csv('file.txt', sep='\t', comment='#', header=[0, 1])
df.columns = df.columns.droplevel(1)
```

**Always keep the `#` lines.** They record when the data were retrieved and explain every code in the file.

## Download with Python: `dataretrieval`

USGS maintains a Python package, [`dataretrieval`](https://github.com/DOI-USGS/dataretrieval-python), that downloads data straight into a pandas DataFrame. That makes your analysis reproducible from the very first step. Add it to your project with:

```bash
uv add dataretrieval
```

The USGS data services and the package's functions are being updated, so follow the examples in the [package's documentation](https://doi-usgs.github.io/dataretrieval-python/) for the current way to request each kind of data.

```{tip}
Whichever way you download data, **save a copy of the raw file** in your project's `data/` folder and never edit it by hand. Do all cleaning in code. Provisional data (code `P`) can be revised later, so record the date you downloaded the data.
```

## Data outside the U.S.

Many countries run similar networks. For example, the [Water Survey of Canada](https://wateroffice.ec.gc.ca/), and the [Global Runoff Data Centre](https://grdc.bafg.de/) for river discharge worldwide.
