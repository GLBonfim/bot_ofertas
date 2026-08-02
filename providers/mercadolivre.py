from urllib.parse import quote_plus

import requests

from models.product import Product
from .base import BaseProvider


class MercadoLivreProvider(BaseProvider):
    BASE_URL = "https://api.mercadolibre.com/sites/MLB/search"
    TRENDS_URL = "https://api.mercadolibre.com/trends/MLB"
    HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/127.0.0.0 Safari/537.36"
        ),
        "Accept": "application/json",
    }

    def __init__(self, limit=20, timeout=12):
        self.limit = limit
        self.timeout = timeout

    def get_trending_terms(self, limit=20):
        try:
            response = requests.get(
                self.TRENDS_URL,
                headers=self.HEADERS,
                timeout=self.timeout,
            )
            response.raise_for_status()
            payload = response.json()
            return [entry.get("keyword", "").strip() for entry in payload[:limit] if entry.get("keyword")]
        except Exception:
            return []

    def search(self, keyword):
        params = {
            "q": keyword,
            "limit": self.limit,
        }

        try:
            response = requests.get(
                self.BASE_URL,
                params=params,
                headers=self.HEADERS,
                timeout=self.timeout,
            )
            response.raise_for_status()
        except Exception:
            return []

        payload = response.json()
        results = payload.get("results", [])
        products = []

        for item in results:
            title = item.get("title", "")
            price = float(item.get("price") or 0)
            old_price_value = item.get("original_price")
            old_price = float(old_price_value) if old_price_value else 0

            if old_price > 0 and price > 0 and old_price > price:
                discount = int(round((old_price - price) * 100 / old_price))
            else:
                discount = 0
                old_price = price

            url = item.get("permalink") or f"https://lista.mercadolivre.com.br/{quote_plus(keyword)}"
            image = item.get("thumbnail", "")
            sold_count = int(item.get("sold_quantity") or 0)

            products.append(
                Product(
                    title=title,
                    price=price,
                    old_price=old_price,
                    discount=discount,
                    image=image,
                    url=url,
                    store="Mercado Livre",
                    sold_count=sold_count,
                )
            )

        return products
