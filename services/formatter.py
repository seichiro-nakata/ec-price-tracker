from datetime import datetime, timezone, timedelta


def format_product(product: dict) -> dict:
    jst = timezone(timedelta(hours=9))
    now = datetime.now(jst)

    rating = product.get("rating", {})

    return {
        "id": product.get("id", ""),
        "title": product.get("title", ""),
        "price": product.get("price", ""),
        "category": product.get("category", ""),
        "rate": rating.get("rate", ""),
        "count": rating.get("count", ""),
        "updated_at": now.strftime("%Y-%m-%d %H:%M:%S"),
    }