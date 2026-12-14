# Relating film force to room-temperature wafer bow

The comparison unit is one growth pressure. The Figure 1c mean stress at 800 nm supplies the growth force of the top layer. The Figure 1d measured room-temperature bow supplies the outcome. The paper gives the bow measurement resolution as ±10 µm. The published calculated bow is a separate reference series.

## Parameters

| Input | Default | Basis |
|---|---:|---|
| Wafer diameter and substrate thickness | 150 mm, 1.0 mm | Reported for the p-type Si(111) substrates in Ghosh et al. (2025). The mechanics calculation assumes a free wafer and the full diameter as the bow span. |
| Top-layer thickness | 800 nm | The Figure 1c endpoint. The nominal growth range in the experimental section is 750–800 nm. |
| Nucleation-layer thickness | 150 nm | Two growth stages of 10 and 140 nm, described in Ghosh et al. (2025). |
| Si(111) symmetric biaxial modulus | 229.1 GPa | Hopcroft et al. give the (111) relation in Section IV.D. The room-temperature stiffnesses 165.7, 63.9 and 79.6 GPa for C11, C12 and C44 give 229.08 GPa. |
| Top-layer tensile stress increment on cooldown | +1.0 GPa | Approximation quoted in the introduction to Ghosh et al. (2025) for growth near 1000 °C. The reported series was grown at 1050 °C. |
| Nucleation-layer growth and cooldown stresses | +1.5 GPa, approximately +0.5 GPa | Transferred from a separate growth series, Ghosh et al. (2023), Section 4.2 and Figure 7. The reported growth stress in that work was 1.5 ± 0.1 GPa. Figure 7 also supports approximately +1.1 GPa as an alternate top-layer thermal increment. |
| Bare-wafer bow | 0 µm | Assumed in the unfitted scenario. A signed initial bow can be supplied in the calculation. |

## Calculation and interpretation

A layer with mean stress in GPa and thickness in nm carries a force per unit width in N/m equal to their numerical product. For total layer force per unit width *N*, the small-deflection Stoney curvature change is Δκ = 6*N*/(*M t*²), with the substrate biaxial modulus *M* in Pa and substrate thickness *t* in m. The corresponding signed center-to-edge displacement is Δ*b* ≈ Δκ *D*²/8 for uniform curvature across diameter *D*. Tensile film load is assigned a positive curvature change. The measured bow is plotted on a positive scale in the source. The sign comparison assumes positive concave bow for the measured wafers.

The growth-only scenario converts just the top-layer growth force into a signed bow change using room-temperature substrate stiffness. The unfitted corrected scenario adds the top-layer cooldown force and both nucleation-layer forces. This computation assumes elastic retention of each layer's growth force during cooldown. Cracking and relaxation can change the retained force. The full-diameter approximation also assumes a uniform spherical curvature. The article reports wafer diameter but does not specify the effective span for the measured bow in Figure 1d.

The published growth traces share a post-nucleation zero. That reference preserves the top-layer force change but removes the absolute force carried by the nucleation layer. Bare-wafer curvature, actual thermal stresses by pressure and relaxation during cooldown cannot be recovered separately from these curves and the final bow. A held-out offset is the average measured bow minus growth-only prediction at the other measured pressures. It accounts for their combined effect; its numerical value is not a measurement of any individual layer stress.

The default geometry converts 1 N/m to 0.07366 µm of bow. At 800 nm, +0.1 GPa adds 5.89 µm. Across 150 nm, +0.1 GPa adds 1.10 µm. The nominal corrected model adds 1100 N/m to the growth-only load. The alternate top-layer thermal estimate of +1.1 GPa adds another 80 N/m. Prediction scales with the square of the effective diameter and inversely with the square of substrate thickness.

## Pressure controls

Each pressure-only model fits an intercept and slope by ordinary least squares to either pressure in Torr or the natural log of pressure divided by 1 Torr. Each training set excludes its target. The primary cohort uses the other intact conditions, and the all-five sensitivity includes the cracked condition whenever it is available for training. The transferred stack uses fixed inputs and has no fitted intercept. Model residuals are prediction minus measurement.

The pressure_fit column marks targets inside or outside the training pressure range. The two interior intact conditions test interpolation. The low and high ends test extrapolation. These small within-study comparisons do not establish out-of-lot accuracy. Growth stress is an additional measured input, while the pressure controls use a setting known before deposition.

## References

- S. Ghosh et al. (2025). Buffer-less gallium nitride high electron mobility heterostructures on silicon. *Advanced Materials*, 37, 2413127. See Figure 1, its caption, the Introduction and Experimental Section. [Article](https://doi.org/10.1002/adma.202413127) · [Open full text](https://orca.cardiff.ac.uk/id/eprint/175019/)
- S. Ghosh et al. (2023). Design of step-graded AlGaN buffers for GaN-on-Si heterostructures grown by MOCVD. *Semiconductor Science and Technology*, 38, 044001. See Section 4.2 and Figures 4 and 7. [Article](https://doi.org/10.1088/1361-6641/acb9b6) · [Open full text](https://cronfa.swan.ac.uk/Record/cronfa66871/Download/66871__31125__12596a84504546ce8bd6ed0167765f3d.pdf)
- M. A. Hopcroft, W. D. Nix and T. W. Kenny (2010). What is the Young's modulus of silicon? *Journal of Microelectromechanical Systems*, 19, 229–238. [Article](https://doi.org/10.1109/JMEMS.2009.2039697) · [Open full text](https://people.eecs.berkeley.edu/~pister/147fa15/Resources/Hopcroft10.pdf)
- G. C. A. M. Janssen et al. (2009). Celebrating the 100th anniversary of the Stoney equation for film stress. *Thin Solid Films*, 517, 1858–1867. Includes the modified equation for Si(111) wafers. [Article](https://doi.org/10.1016/j.tsf.2008.07.014)
