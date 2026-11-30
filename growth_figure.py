"""Plot representative digitized traces and compare single-run and multi-run endpoints."""
from pathlib import Path
import csv
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from analyze_bow import endpoints, save_csv

ROOT = Path(__file__).resolve().parent
COLORS = ["#123b69", "#5489a1", "#b68b25", "#d47e43", "#8a3028"]

def main():
    with (ROOT/"data/growth-traces.csv").open() as f:
        samples = list(csv.DictReader(f))
    c = Canvas(str(ROOT/"figures/growth-history.pdf"), pagesize=(520,240), invariant=1)
    c.setTitle("Film force accumulated during growth")
    c.setFont("Helvetica",10)
    c.drawString(22,221,"Film force per unit width (N/m)")
    x = lambda h: 66 + (h-0.1)*575
    y = lambda force: 191 + force*0.193
    for force in range(-800,1,200):
        c.setStrokeColor(HexColor("#dedede"))
        c.line(65,y(force),472,y(force))
        c.drawRightString(54,y(force)-3,str(force))
    for nm in range(100,801,100):
        c.drawCentredString(x(nm/1000),23,str(nm))
    c.drawCentredString(267,6,"Deposited thickness (nm)")
    comparisons = []
    for i, source in enumerate(endpoints()):
        pressure = source["pressure_torr"]
        points = [(float(r["thickness_um"]),float(r["force_N_per_m"])) for r in samples if float(r["pressure_torr"]) == pressure]
        points.sort()
        c.setStrokeColor(HexColor(COLORS[i]))
        c.setFillColor(HexColor(COLORS[i]))
        c.drawString(65+i*82,205,f"{pressure:g} Torr")
        for (a,b),(d,e) in zip(points,points[1:]):
            c.line(x(a),y(b),x(d),y(e))
        for h,v in points:
            c.circle(x(h),y(v),1.25,stroke=0,fill=1)
        h, f = points[-1]
        if h != 0.8:
            raise ValueError("800 nm endpoint missing")
        stress = f/800
        mean = source["mean_growth_stress_gpa"]
        comparisons.append(dict(pressure_torr=pressure,trace_stress_gpa=stress,ensemble_stress_gpa=mean,trace_minus_ensemble_gpa=stress-mean))
    c.save()
    save_csv(ROOT/"results/endpoint-crosscheck.csv", comparisons)

if __name__ == "__main__":
    main()
