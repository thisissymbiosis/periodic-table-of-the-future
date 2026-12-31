"""Recomputes the published figures from the tables. Needs only Python 3.
Vuelve a calcular las cifras publicadas a partir de las tablas. Solo necesita Python 3.

    python3 check.py
"""
import csv, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
bad = []


def read(name):
    with open(os.path.join(HERE, "data", "en", name + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def show(label, got, published):
    ok = got == published
    if not ok:
        bad.append(label)
    print(f"{'ok ' if ok else 'BAD'}  {label}: {got}" + ("" if ok else f"  (published: {published})"))


def auc(yes, no):
    return sum((a > b) + 0.5 * (a == b) for a in yes for b in no) / (len(yes) * len(no))


def ranks(v):
    s = sorted(v)
    return [s.index(x) + (s.count(x) - 1) / 2 for x in v]


def spearman(a, b):
    a, b = ranks(a), ranks(b)
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    top = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    return top / (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5


cases = read("past_cases")
arrived = [c for c in cases if c["outcome"] == "arrived"]
others = [c for c in cases if c["outcome"] != "arrived"]
print("The 149 past cases")
show("arrived, not arrived", (len(arrived), len(others)), (99, 50))
show("H1, full prediction holds", sum(c["inside_95"] == "1" for c in cases), 147)
show("H1, real year inside, if arrived", sum(c["inside_95_if_arrived"] == "1" for c in arrived), 98)
lo, year, hi = ([int(c[k]) for c in arrived] for k in ("low_95", "arrival_year", "high_95"))
strict = [sum(a - m <= y <= b + m for a, y, b in zip(lo, year, hi)) for m in (0, 1)]
print(f"     the printed bounds are rounded to whole years: {strict[0]} inside, {strict[1]} with one year of margin")
yes, no = [float(c["p_arrived_2026"]) for c in arrived], [float(c["p_arrived_2026"]) for c in others]
show("H3, area under the curve", round(auc(yes, no), 2), 0.57)
random.seed(1)
boot = sorted(auc(random.choices(yes, k=len(yes)), random.choices(no, k=len(no))) for _ in range(2000))
print(f"     its 95% interval by resampling: {boot[50]:.2f} to {boot[1949]:.2f}  (published: 0.48 to 0.66)")

past = read("present_from_the_past")
show("H5, real number inside", sum(int(r["low_95"]) <= int(r["in_use_2026"]) <= int(r["high_95"]) for r in past), 5)
jobs = read("jobs_vs_ilo")
rho = spearman([float(r["automatable_share_2035"]) for r in jobs], [float(r["ilo_exposure"]) for r in jobs])
show("H6, correlation with the ILO index", round(rho, 2), 0.58)
print("     H2 and H4 cannot be recomputed from these tables")

print("\nThe 90 technologies")
tech = read("technologies")
symbols = {t["symbol"] for t in tech}
show("technologies", len(symbols), 90)
y2050 = next(r for r in read("count_by_year") if r["year"] == "2050")
show("in use in 2050, 95% range", (int(y2050["low_95"]), int(y2050["high_95"])), (20, 57))
show("chances never fall over time", all(int(t["p_2035"]) <= int(t["p_2050"]) <= int(t["p_2075"]) <= int(t["p_2100"]) for t in tech), True)

print("\nThe articles")
art = read("articles")
show("records", len(art), 280)
show("different articles", len({a["doi"] or a["arxiv"] or a["url"] or a["title"] for a in art}), 278)
show("records read in full", sum(a["read"] == "full" for a in art), 190)
show("every article belongs to a technology", all(a["technology"] in symbols for a in art), True)

print("\nThe jobs")
weight = {}
for t in read("job_tasks"):
    weight[t["job_id"]] = weight.get(t["job_id"], 0) + int(t["weight"])
show("jobs with tasks", len(weight), 39)
show("task weights add up to 100", all(v == 100 for v in weight.values()), True)

print("\n" + ("Everything matches." if not bad else "These do not match: " + "; ".join(bad)))
raise SystemExit(1 if bad else 0)
