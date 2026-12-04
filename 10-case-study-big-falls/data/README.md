# Data for module 10

## Flume runs (`flume_runs.csv`)

Ten runs in a laboratory flume 1.2 m wide with a gravel bed, from a TechGirls lab day. For each run:

| Column | Meaning |
|---|---|
| `Trial` | run number |
| `S_perc` | flume slope [%] |
| `Tg_cm` | tailgate height [cm]. The tailgate at the downstream end holds the water back; at 16 cm it backs the water up and the flow is not uniform |
| `Q_cms` | discharge [m³/s] |
| `havg_cm` | average flow depth [cm] |
| `Movement` | whether grains on the bed moved: `No`, `Slightly`, or `Yes` |
| `Dsmallest_mm`, `Dlargest_mm` | diameters of the smallest and largest grains seen moving [mm] (0 when nothing moved) |

The notebooks also use the annual peak flows for the New River at Radford in [`08-pandas/data/`](../../08-pandas/data/README.md).
