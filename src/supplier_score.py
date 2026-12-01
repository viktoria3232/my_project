"""Прозрачная оценка поставщиков для оптовой закупки (учебный компонент).

Вход : CSV с колонками supplier,price,delivery_days,rating,defect_rate
Выход: таблица рангов с разложением оценки по критериям (объяснимость).
Правило: решение принимает человек; в оценке не используются
         признаки, не относящиеся к условиям поставки (регион, размер, возраст компании).
"""
import csv
import sys

WEIGHTS = {"price": 0.40, "delivery": 0.20, "rating": 0.25, "quality": 0.15}


def _norm_low_is_better(value, values):
    lo, hi = min(values), max(values)
    return 1.0 if hi == lo else (hi - value) / (hi - lo)


def _norm_high_is_better(value, values):
    lo, hi = min(values), max(values)
    return 1.0 if hi == lo else (value - lo) / (hi - lo)


def score_suppliers(rows):
    """Возвращает список словарей, отсортированный по убыванию оценки."""
    if not rows:
        raise ValueError("пустой список поставщиков")
    for r in rows:
        if float(r["price"]) <= 0 or int(r["delivery_days"]) < 0:
            raise ValueError(f"некорректные данные: {r['supplier']}")
    prices = [float(r["price"]) for r in rows]
    days = [int(r["delivery_days"]) for r in rows]
    rates = [float(r["rating"]) for r in rows]
    defects = [float(r["defect_rate"]) for r in rows]
    result = []
    for r in rows:
        parts = {
            "price": _norm_low_is_better(float(r["price"]), prices),
            "delivery": _norm_low_is_better(int(r["delivery_days"]), days),
            "rating": _norm_high_is_better(float(r["rating"]), rates),
            "quality": _norm_low_is_better(float(r["defect_rate"]), defects),
        }
        total = sum(WEIGHTS[k] * v for k, v in parts.items()) * 100
        result.append({"supplier": r["supplier"], "score": round(total, 1),
                       **{k: round(v * WEIGHTS[k] * 100, 1) for k, v in parts.items()}})
    return sorted(result, key=lambda x: (-x["score"], x["supplier"]))


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print(f"{'Поставщик':<20}{'Итого':>7}{'Цена':>7}{'Срок':>7}{'Рейтинг':>9}{'Качество':>10}")
    for r in score_suppliers(rows):
        print(f"{r['supplier']:<20}{r['score']:>7}{r['price']:>7}{r['delivery']:>7}{r['rating']:>9}{r['quality']:>10}")
    print("Рекомендация носит справочный характер; решение принимает закупщик.")


if __name__ == "__main__":
    main(sys.argv[1])
