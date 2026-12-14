"""Compare signed bow models and evaluate absolute bow against the study limit."""
import csv
from math import log, sqrt
from pathlib import Path
from statistics import linear_regression, mean

from reportlab.lib.colors import HexColor
from reportlab.pdfgen.canvas import Canvas

from mechanics import corrected_bow_um, growth_bow_um, held_out_offset_um

ROOT = Path(__file__).resolve().parent
LIMIT = 50.0
RESOLUTION = 10.0
MODELS = {
    "growth_only_um": "Top-layer growth contribution only",
    "top_cooldown_um": "Top-layer growth and cooldown",
    "transferred_stack_um": "Transferred-stress stack scenario",
    "loo_offset_model_um": "Growth with held-out common offset",
    "loo_mean_bow_um": "Held-out mean bow baseline",
    "loo_pressure_um": "Held-out linear pressure baseline",
    "loo_log_pressure_um": "Held-out log pressure baseline",
    "published_calculated_bow_um": "Authors' calculation",
}


def save_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        for row in rows:
            writer.writerow({k: round(v, 5) if isinstance(v, float) else v for k, v in row.items()})


def endpoints():
    file = ROOT / "data/figure1_endpoints_digitized.csv"
    with file.open(encoding="utf-8-sig", newline="") as f:
        rows = [{key: float(value) if value else None for key, value in row.items()} for row in csv.DictReader(f)]
    if sorted(r["pressure_torr"] for r in rows) != [18, 37.5, 75, 125, 200]:
        raise ValueError("Unexpected pressure grid.")
    return rows


def predictions(rows, include_cracked=False):
    observed = {r["pressure_torr"]: r["measured_bow_um"] for r in rows}
    growth = {r["pressure_torr"]: growth_bow_um(r["mean_growth_stress_gpa"]) for r in rows}
    training = [p for p, b in observed.items() if b is not None and (p != 200 or include_cracked)]
    for row in rows:
        p, s, b = row["pressure_torr"], row["mean_growth_stress_gpa"], row["measured_bow_um"]
        row["growth_only_um"] = growth[p]
        row["top_cooldown_um"] = corrected_bow_um(s, nucleation_nm=0)
        row["transferred_stack_um"] = corrected_bow_um(s)
        row["held_out_offset_um"] = held_out_offset_um(p,growth,observed,training)
        row["loo_offset_model_um"] = growth[p] + row["held_out_offset_um"]
        fit = [k for k in training if k != p]
        bows = [observed[k] for k in fit]
        row["loo_mean_bow_um"] = mean(bows)
        row["pressure_fit"] = "interpolation" if min(fit) < p < max(fit) else "extrapolation"
        for key, transform in (("loo_pressure_um", float), ("loo_log_pressure_um", log)):
            slope, intercept = linear_regression([transform(k) for k in fit], bows)
            row[key] = intercept + slope * transform(p)
        for key in MODELS:
            row[key.replace("_um","_residual_um")] = None if b is None or row[key] is None else row[key]-b
        row["damage"] = "cracking reported" if p == 200 else "no cracking reported"
        row["margin_um"] = None if b is None else LIMIT-abs(b)
        # The paper provides 75 Torr numerically; other measured bars incur a digitization allowance.
        allowance = 0 if p == 75 else 1
        row["reading_allowance_um"] = None if b is None else allowance
        row["low_magnitude_um"] = None if b is None else max(0,abs(b)-RESOLUTION-allowance)
        row["high_magnitude_um"] = None if b is None else abs(b)+RESOLUTION+allowance
        if b is None:
            decision = "unmeasured"
        elif row["high_magnitude_um"] <= LIMIT:
            decision = "within benchmark"
        elif row["low_magnitude_um"] > LIMIT:
            decision = "above benchmark"
        else:
            decision = "overlaps benchmark"
        row["benchmark_class"] = decision
    return rows


def scores(rows, cohort):
    observed = [r for r in rows if r["measured_bow_um"] is not None
                and (cohort == "all five" or r["pressure_torr"] != 200)]
    output = []
    for key,name in MODELS.items():
        err = [r[key]-r["measured_bow_um"] for r in observed if r[key] is not None]
        if not err:
            continue
        output.append(dict(cohort=cohort,model=key,description=name,count=len(err),mae_um=mean(map(abs,err)),
                           rmse_um=sqrt(mean(v*v for v in err)),mean_signed_error_um=mean(err)))
    return output


def sensitivity(rows):
    settings = [("reference scenario",{}),("top cooldown 1.1 GPa",{"top_thermal_gpa":1.1}),
                ("nucleation growth 1.4 GPa",{"nucleation_growth_gpa":1.4}),
                ("nucleation growth 1.6 GPa",{"nucleation_growth_gpa":1.6}),
                ("remove nucleation terms",{"nucleation_nm":0}),
                ("hypothetical 140 mm measurement span",{"diameter_mm":140})]
    output = []
    for name,params in settings:
        for r in rows:
            pred = corrected_bow_um(r["mean_growth_stress_gpa"], **params)
            b = r["measured_bow_um"]
            output.append(dict(scenario=name,pressure_torr=r["pressure_torr"],prediction_um=pred,
                               change_from_reference_um=pred-r["transferred_stack_um"],
                               residual_um=None if b is None else pred-b))
    return output


def draw(rows, path):
    c = Canvas(str(path), pagesize=(535,253),invariant=1)
    c.setTitle("Room-temperature bow by growth pressure")
    x=lambda p: 55+float(p)*2.12
    y=lambda b: 43+float(b)*2.02
    c.setFont("Helvetica",9)
    c.drawString(22,235,"Room-temperature bow (µm)")
    for b in (0,20,40,50,60,80):
        c.setStrokeColor(HexColor("#aaa6a1" if b==50 else "#dfdfdf"))
        c.setDash(3,2) if b==50 else c.setDash()
        c.line(55,y(b),489,y(b))
        c.drawRightString(47,y(b)-3,str(b))
    c.setDash()
    c.drawString(57,y(50)+3,"50 µm benchmark")
    palette=["#212426","#08757a","#a14c20"]
    labels=["Measured (±10 µm)","Transferred-stress scenario","Published calculation"]
    for row in rows:
        p=row["pressure_torr"]
        c.setFillColor(HexColor("#202325"))
        c.drawCentredString(x(p),27,f"{p:g}")
        b=row["measured_bow_um"]
        if b is not None:
            c.setStrokeColor(HexColor(palette[0]))
            c.line(x(p),y(b-10),x(p),y(b+10))
            for k in [-10,10]: c.line(x(p)-3,y(b+k),x(p)+3,y(b+k))
            c.circle(x(p),y(b),3,stroke=0,fill=1)
        else:
            c.drawCentredString(x(p)-7,48,"unmeasured")
        for k,col,offset in [("transferred_stack_um",palette[1],-4),("published_calculated_bow_um",palette[2],4)]:
            c.setFillColor(HexColor(col))
            xx,yy=x(p)+offset,y(row[k])
            if offset<0: c.rect(xx-2.6,yy-2.6,5.2,5.2,stroke=0,fill=1)
            else:
                line=c.beginPath(); line.moveTo(xx,yy+3.4); line.lineTo(xx-3.4,yy-2.8); line.lineTo(xx+3.4,yy-2.8); line.close()
                c.drawPath(line,stroke=0,fill=1)
    c.setFillColor(HexColor("#202325")); c.drawCentredString(278,10,"Growth pressure (Torr)")
    for xx,lab,col in zip([56,193,365],labels,palette):
        c.setFillColor(HexColor(col)); c.drawString(xx,216,lab)
    c.save()


def main():
    rows = predictions(endpoints())
    out=ROOT/"results"; out.mkdir(exist_ok=True)
    fig=ROOT/"figures"; fig.mkdir(exist_ok=True)
    save_csv(out/"bow-comparison.csv",rows)
    all_rows = predictions(endpoints(), include_cracked=True)
    save_csv(out/"bow-comparison-all-five.csv", all_rows)
    save_csv(out/"model-scores.csv", scores(rows,"four intact") + scores(all_rows,"all five"))
    save_csv(out/"model-sensitivity.csv",sensitivity(rows))
    draw(rows, fig/"bow-comparison.pdf")


if __name__ == "__main__":
    main()
