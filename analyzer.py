from dataclasses import dataclass

@dataclass
class Purchase:
    date: str
    category: str
    name: str
    price: float
    qty: float


def _parse_line(line: str):
    """Возвращает Purchase или None, если строка плохая."""
    if not line.strip():
        return None

    parts = [p.strip() for p in line.strip().split(";")]
    if len(parts) != 5:
        return None

    date, category, name, price_s, qty_s = parts

    try:
        price = float(price_s)
        qty = float(qty_s)
    except ValueError:
        return None

    if price < 0 or qty < 0:
        return None

    return Purchase(date, category, name, price, qty)


def read_purchases(path: str) -> list[dict]:
    purchases = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            p = _parse_line(line)
            if p:
                purchases.append({
                    "date": p.date,
                    "category": p.category,
                    "name": p.name,
                    "price": p.price,
                    "qty": p.qty
                })
    return purchases


def count_errors(path: str) -> int:
    errors = 0
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            if _parse_line(line) is None:
                errors += 1
    return errors


def total_spent(purchases) -> float:
    return sum(p["price"] * p["qty"] for p in purchases)


def spent_by_category(purchases) -> dict:
    result = {}
    for p in purchases:
        cost = p["price"] * p["qty"]
        result[p["category"]] = result.get(p["category"], 0) + cost
    return result


def top_n_expensive(purchases, n=3):
    return sorted(
        purchases,
        key=lambda p: p["price"] * p["qty"],
        reverse=True
    )[:n]


def write_report(purchases, errors, out_path):
    lines = []
    lines.append(f"Valid purchases: {len(purchases)}")
    lines.append(f"Invalid lines: {errors}")
    lines.append(f"Total spent: {total_spent(purchases):.2f}")
    lines.append("")

    lines.append("Spent by category:")
    for cat, amount in spent_by_category(purchases).items():
        lines.append(f"  {cat}: {amount:.2f}")

    lines.append("")
    lines.append("Top 3 expensive purchases:")
    for p in top_n_expensive(purchases, 3):
        lines.append(
            f"  {p['name']} ({p['category']}): "
            f"{p['price'] * p['qty']:.2f}"
        )

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))