# Predicting incoming wafer bow from film growth stress

The measured bow on 150 mm silicon wafers increased from approximately 23 to 56 µm as growth pressure rose from 18 to 200 Torr. Only 18 and 37.5 Torr were clearly below the study's 50 µm benchmark at the reported resolution. The 75 Torr value was 48 ± 10 µm. The 125 and 200 Torr central readings were above 50 µm, but their measurement bands also crossed the limit. Cracking was reported at 200 Torr, where Figure 1d also shows a measured bow.

[White paper (PDF)](Wafer-Bow-White-Paper.pdf) · [Editable paper (Word)](Wafer-Bow-White-Paper.docx) · [Executed notebook](reproduce.ipynb)

## Experimental evidence

Ghosh and colleagues published representative stress–thickness histories, multi-run final mean growth stress at 800 nm and measured and calculated bow in Figure 1b–d. This repository uses digitizations of the version-of-record PDF, with numerically stated values from the article taking precedence. The [original figure and PDF](https://cronfa.swan.ac.uk/Record/cronfa71579/Download/71579__36497__1131a10e983043879ea004821367c451.pdf#page=3) and [Cambridge dataset description](https://doi.org/10.17863/CAM.114906) are publicly accessible. The Excel archive could not be retrieved during preparation. The included figure crops, coordinates and [calibration notes](data/figure1_digitization.md) make each reading inspectable. [Source article](https://doi.org/10.1002/adma.202413127)

## Analysis and results

| Pressure (Torr) | Mean growth stress (GPa) | Measured bow (µm) | Margin to 50 µm | Geometry with reading allowance | Damage observation |
|---:|---:|---:|---:|---|---|
| 18 | −0.90 | 23 | +27 | Below | No cracking reported |
| 37.5 | −0.84 | 29 | +21 | Below | No cracking reported |
| 75 | −0.59 | 48 | +2 | Overlaps | No cracking reported |
| 125 | −0.47 | 55 | −5 | Overlaps | No cracking reported |
| 200 | −0.41 | 56 | −6 | Overlaps | Cracking reported |

The Stoney model with transferred nucleation and cooldown stresses yielded approximately 2.7 µm mean absolute error for the four intact pressures. A leave-one-pressure-out offset gave 3.6 µm, versus 17 µm using the other three measured bows alone. Across all five pressures the corresponding errors were 2.4, 2.8 and 16.2 µm. These within-study differences must be interpreted against ±10 µm instrument resolution. A scalar bow cannot establish the absence of damage or predict handling yield from this series.

## Predictive value of film stress beyond growth pressure

Two simpler models use growth pressure alone. Each fit omits the pressure being predicted, just as the fitted stress offset does. The comparison tests whether the recorded recipe setting already explains much of the bow trend.

| Mean absolute error (µm) | Other pressures’ mean | Linear pressure | Log pressure | Growth plus fitted offset | Specified stack |
|---|---:|---:|---:|---:|---:|
| Four intact conditions | 17.00 | 7.11 | 4.78 | 3.64 | 2.73 |
| All five conditions | 16.20 | 12.10 | 5.04 | 2.76 | 2.36 |

Across the four intact conditions, adding the stress measurement through the offset model improves MAE by **1.14 µm** over the log-pressure fit. That difference is small relative to the reported ±10 µm bow resolution. The end pressures require extrapolation when withheld. Measuring incoming bow and checking for damage remain important near the benchmark, especially at 200 Torr where cracking was observed. [Methods and assumptions](mechanics-notes.md)

- [Measured and predicted bow](results/bow-comparison.csv), with held-out offsets trained on intact pressures only. At 200 Torr, all four intact pressures form the training set.
- [All-five-pressure comparison](results/bow-comparison-all-five.csv), with the held-out models refitted within this cohort.
- [Model errors](results/model-scores.csv) and [sensitivity to stress and measurement span](results/model-sensitivity.csv).
- [Representative endpoint cross-check](results/endpoint-crosscheck.csv), [window slopes](results/growth-windows.csv) and [force at selected thicknesses](results/growth-endpoints.csv).
- [Reconstructed stress histories](figures/growth-history.pdf), [bow comparison](figures/bow-comparison.pdf) and [model assumptions and parameter sources](mechanics-notes.md).

## Reproduction

Use Python 3.12 from this directory. An existing Jupyter environment can also run reproduce.ipynb. The scripts operate on the included CSVs without a network connection.

```shell
python -m pip install -r requirements.txt
python growth.py
python analyze_bow.py
python growth_figure.py
```

Pressures are the units of comparison. The growth curves come from representative runs, while Figure 1c reports averages across runs. Replicate counts and wafer-level linkage are unknown. No post-growth manufacturing outcome was measured.

## License

The original analysis software and accompanying documentation are available under the [MIT License](LICENSE). The Ghosh et al. figure excerpts retain their [CC BY 4.0 attribution](data/figure1_digitization.md).

<!-- Summary of film-stress models and wafer bow screening. -->
