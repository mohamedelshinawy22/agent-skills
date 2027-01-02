import csv, sys
from datetime import date, timedelta
from html import escape
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
DEPOSIT = 0.5
VALID_DAYS = 14
MAX_DISCOUNT = 15


def load_prices():
    with open(SKILL / "prices.csv", encoding="utf-8-sig") as f:
        return {row["code"]: row for row in csv.DictReader(f)}


def build(items, prices):
    lines = []
    for item in items:
        code, _, qty = item.partition(":")
        if code not in prices:
            sys.exit(f"الكود مش في القايمة: {code} | الموجود: {', '.join(prices)}")
        if not qty.isdigit() or int(qty) < 1:
            sys.exit(f"العدد غلط: {item}")
        price = int(prices[code]["price"])
        lines.append((prices[code]["name"], int(qty), price, int(qty) * price))
    return lines


def take_discount(items):
    found = [i for i in items if i.startswith("discount:")]
    rest = [i for i in items if i not in found]
    percent = int(found[0].split(":")[1]) if found else 0
    if not 0 <= percent <= MAX_DISCOUNT:
        sys.exit(f"أقصى خصم {MAX_DISCOUNT}%. اسأل صاحب الشغل.")
    return rest, percent


def save(client, lines, total):
    rows = "".join(
        f"<tr><td>{n}</td><td>{q}</td><td>{p:,}</td><td>{s:,}</td></tr>"
        for n, q, p, s in lines
    )
    until = date.today() + timedelta(days=VALID_DAYS)
    html = (SKILL / "template.html").read_text(encoding="utf-8")
    for key, value in {
        "CLIENT": escape(client),
        "ROWS": rows,
        "TOTAL": f"{total:,}",
        "DEPOSIT": f"{total * DEPOSIT:,.0f}",
        "UNTIL": f"{until:%d/%m/%Y}",
    }.items():
        html = html.replace("{{" + key + "}}", value)
    out = Path("quotes") / f"{client.replace('/', '-')}.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit('الاستخدام: quote.py "اسم العميل" كود:عدد')
    client, *items = sys.argv[1:]
    items, percent = take_discount(items)
    lines = build(items, load_prices())
    total = sum(line[3] for line in lines)
    for name, qty, price, subtotal in lines:
        print(f"{name}: {qty} × {price:,} = {subtotal:,}")
    if percent:
        cut = total * percent // 100
        total -= cut
        lines.append((f"خصم {percent}%", 1, -cut, -cut))
        print(f"الخصم {percent}%: {cut:,}")
    print(f"الإجمالي: {total:,} جنيه")
    print(f"العربون: {total * DEPOSIT:,.0f} جنيه")
    print(f"الملف: {save(client, lines, total)}")
