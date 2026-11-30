"""Layer force and signed wafer bow in the small-deflection Stoney model."""

from math import isfinite
from statistics import mean


def bow_um_from_load(load_n_per_m, *, diameter_mm=150.0, substrate_mm=1.0,
                     modulus_gpa=229.1):
    """Convert film force/width to a full-span signed center-to-edge bow change.

    A tensile layer load gives positive bow. The modulus is the room-temperature
    (111) silicon biaxial modulus. Diameter denotes the assumed measurement span.
    """
    dimensions = (diameter_mm, substrate_mm, modulus_gpa)
    if any(not isfinite(value) or value <= 0 for value in dimensions):
        raise ValueError("Diameter, substrate thickness, and modulus must be positive and finite")
    if not isfinite(load_n_per_m):
        raise ValueError("Layer force per unit width must be finite")
    curvature_per_m = 6 * load_n_per_m / (modulus_gpa * 1e9 * (substrate_mm * 1e-3) ** 2)
    return curvature_per_m * (diameter_mm * 1e-3) ** 2 * 1e6 / 8


def layer_load_n_per_m(stress_gpa, thickness_nm):
    """A product of GPa and nm is numerically equal to N/m."""
    if not isfinite(thickness_nm) or thickness_nm < 0 or not isfinite(stress_gpa):
        raise ValueError("Layer stress must be finite and thickness nonnegative and finite")
    return stress_gpa * thickness_nm


def growth_bow_um(mean_growth_stress_gpa, *, top_nm=800.0, **geometry):
    """Top-layer growth load expressed as signed bow with the readout modulus."""
    return bow_um_from_load(layer_load_n_per_m(mean_growth_stress_gpa, top_nm), **geometry)


def corrected_bow_um(mean_growth_stress_gpa, *, top_nm=800.0, nucleation_nm=150.0,
                     top_thermal_gpa=1.0, nucleation_growth_gpa=1.5,
                     nucleation_thermal_gpa=0.5, initial_bow_um=0.0, **geometry):
    """Unfitted room-temperature scenario. See mechanics-notes.md for provenance."""
    top_force = layer_load_n_per_m(mean_growth_stress_gpa + top_thermal_gpa, top_nm)
    nucleation_force = layer_load_n_per_m(nucleation_growth_gpa + nucleation_thermal_gpa,
                                          nucleation_nm)
    if not isfinite(initial_bow_um):
        raise ValueError("Initial bow must be finite")
    return initial_bow_um + bow_um_from_load(top_force + nucleation_force, **geometry)


def held_out_offset_um(pressure, growth_bows, measured_bows, training_pressures=None):
    """Mean observed-minus-growth bow excluding the target condition.

    Inputs are mappings keyed by pressure. Missing bow values are represented
    by None. A restricted training set allows the cracked condition to be
    excluded without discarding it as a prediction target.
    """
    candidates = measured_bows.keys() if training_pressures is None else training_pressures
    residuals = [measured_bows[p] - growth_bows[p] for p in candidates
                 if p != pressure and measured_bows.get(p) is not None]
    if not residuals:
        raise ValueError("The offset requires at least one other measured pressure")
    return mean(residuals)
