import csv, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
MIN_SCORE = 60

def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def match(cell, value):
    if value.startswith(">="):
        return cell.isdigit() and int(cell) >= int(value[2:])
    return cell == value

def score(company, rules):
    hits = [r for r in rules if match(company[r["column"]], r["value"])]
    points = sum(int(r["points"]) for r in hits)
    return points, [r["reason"] for r in hits]

def main(path):
    rules = read(HERE / "rules.csv")
    seen, good, missing = set(), [], []
    for row in read(path):
        c = {k: (v or "").strip() for k, v in row.items()}
        if c["name"] in seen:
            print("متكررة:", c["name"])
            continue
        seen.add(c["name"])
        points, why = score(c, rules)
        if points < MIN_SCORE:
            continue
        (good if c["contact"] else missing).append((points, c, why))
    good.sort(key=lambda x: -x[0])
    with open("leads.csv", "w", encoding="utf-8-sig", newline="") as f:
        out = csv.writer(f)
        out.writerow(["score", "name", "contact", "why", "note"])
        for points, c, why in good:
            reason = " + ".join(why)
            out.writerow([points, c["name"], c["contact"], reason, c["note"]])
            print(points, "|", c["name"], "|", reason)
    for points, c, why in missing:
        print("ناقصها وسيلة تواصل:", c["name"])
    print(f"{len(good)} من {len(seen)} يستاهلوا رسالة")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "companies.csv")
