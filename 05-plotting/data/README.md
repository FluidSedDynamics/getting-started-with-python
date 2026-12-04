# Data for module 05

## Sinking Creek survey (`sinking_creek_xs.csv`, `sinking_creek_profile.csv`)

Collected with a level and rod during a TechGirls field day on Sinking Creek, Virginia.

- `sinking_creek_xs.csv`: cross-section survey. `y (m)` is the distance across the channel, and `z (ft)` is the rod reading at each point.
- `sinking_creek_profile.csv`: long profile along the channel. `x (m)` is the distance along the channel, and `z (ft)` is the rod reading.

A bigger rod reading means a lower bed. The rod reading at the water surface for the cross-section was 7.6 ft. The direction of `x` in the long profile was not recorded.

## USGS field measurements (`radford_field_measurements.csv`)

All discharge measurements made by USGS at the New River at Radford, VA gage ([USGS 03171000](https://waterdata.usgs.gov/monitoring-location/03171000/)), 1939–2022, as downloaded from USGS. Key columns: `measurement_dt` (date), `gage_height_va` (gage height [ft]), and `discharge_va` (measured discharge [ft³/s]). These are U.S. Geological Survey data and are in the public domain.
