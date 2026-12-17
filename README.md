# Film growth stress and room-temperature wafer bow

**[Read the full paper (PDF)](paper.pdf)**

## Introduction

A stressed film bends its silicon substrate. Growth stress and thermal contraction during cooling can act in opposite directions, so curvature measured during deposition need not persist at room temperature. Excess bow complicates wafer handling. This study tests how much information a growth-stress measurement adds to the pressure setting already available from the recipe.

## Methodology

Published gallium nitride growth data [1] supplied mean film stress at 800 nm and room-temperature bow at five pressures on 150 mm Si(111). The cracked 200 Torr condition was retained for a secondary analysis. The primary comparison used four intact pressures. Each pressure supplied one summary. The 50 µm benchmark was chosen for this analysis.

The Stoney relation converts film force per unit width to curvature by multiplying by six and dividing by substrate biaxial modulus times squared substrate thickness. The calculation used 229.1 GPa, 1 mm silicon and a full-diameter span. One version specified nucleation and cooling terms from published estimates [1–3]. Another fitted a common offset on the other intact pressures. Linear and log-pressure fits used identical omissions.

## Results

Growth stress became less compressive as pressure increased, leaving more room for tensile loading during cooldown. Measured bow rose from 23 to 55 µm across the intact conditions. The stress model with a fitted offset improved on the log-pressure estimate by 1.14 µm. Including the cracked point in a separate five-condition comparison gave errors of 2.76 and 5.04 µm respectively.

*Digitized measurements, with negative values denoting compressive growth stress*

| Pressure (Torr) | Stress (GPa) | Bow (µm) | Margin to 50 µm |
|---|---|---|---|
| 18 | −0.90 | 23 | +27 |
| 37.5 | −0.84 | 29 | +21 |
| 75 | −0.59 | 48 | +2 |
| 125 | −0.47 | 55 | −5 |
| 200 | −0.41 | 56 | −6 |

## Discussion

The specified stack had the smallest error, but its thermal and nucleation inputs are transferred assumptions. With just four intact conditions, omitting either endpoint requires extrapolation for pressure fits. The 48 µm reading at 75 Torr spans 38–58 µm at the reported resolution. Both higher-pressure readings also overlap the benchmark. The cracked wafer illustrates a separate failure mode that a single bow value cannot capture.

## Conclusion

Growth stress helps explain the pressure trend. Its incremental predictive advantage is too small here to justify replacing direct bow measurements. The 18 and 37.5 Torr conditions have the clearest geometric margins. Damage inspection remains a separate requirement.

## References

1. S. Ghosh et al. Advanced Materials 37 (2025), 2413127, Fig. 1b–d. doi:10.1002/adma.202413127.
2. S. Ghosh et al. Semiconductor Science and Technology 38 (2023), 044001, §4.2.
3. M. A. Hopcroft et al. Journal of Microelectromechanical Systems 19 (2010), 229–238.

## Supporting analysis

[Companion report (PDF)](Wafer-Bow-White-Paper.pdf) · [Editable companion report (Word)](Wafer-Bow-White-Paper.docx) · [Executed notebook](reproduce.ipynb)

<details>
<summary>Detailed measurements, assumptions and source notes</summary>

### Experimental evidence

Ghosh and colleagues published representative stress–thickness histories, multi-run final mean growth stress at 800 nm and measured and calculated bow in Figure 1b–d. This repository uses digitizations of the version-of-record PDF, with numerically stated values from the article taking precedence. The [original figure and PDF](https://cronfa.swan.ac.uk/Record/cronfa71579/Download/71579__36497__1131a10e983043879ea004821367c451.pdf#page=3) and [Cambridge dataset description](https://doi.org/10.17863/CAM.114906) are publicly accessible. The Excel archive could not be retrieved during preparation. The included figure crops, coordinates and [calibration notes](data/figure1_digitization.md) make each reading inspectable. [Source article](https://doi.org/10.1002/adma.202413127)

### Analysis and results

| Pressure (Torr) | Mean growth stress (GPa) | Measured bow (µm) | Margin to 50 µm | Geometry with reading allowance | Damage observation |
|---:|---:|---:|---:|---|---|
| 18 | −0.90 | 23 | +27 | Below | No cracking reported |
| 37.5 | −0.84 | 29 | +21 | Below | No cracking reported |
| 75 | −0.59 | 48 | +2 | Overlaps | No cracking reported |
| 125 | −0.47 | 55 | −5 | Overlaps | No cracking reported |
| 200 | −0.41 | 56 | −6 | Overlaps | Cracking reported |

The Stoney model with transferred nucleation and cooldown stresses yielded approximately 2.7 µm mean absolute error for the four intact pressures. A leave-one-pressure-out offset gave 3.6 µm, versus 17 µm using the other three measured bows alone. Across all five pressures the corresponding errors were 2.4, 2.8 and 16.2 µm. These within-study differences must be interpreted against ±10 µm instrument resolution. A scalar bow cannot establish the absence of damage or predict handling yield from this series.

### Predictive value of film stress beyond growth pressure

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

</details>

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
