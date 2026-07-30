from random import randint
from urllib.parse import quote_plus

from models.product import Product
from .base import BaseProvider


class FakeProvider(BaseProvider):

    def get_trending_terms(self, limit=20):
        trending = [
            "iphone",
            "samsung galaxy",
            "fone bluetooth",
            "air fryer",
            "cafeteira",
            "notebook",
            "smart tv",
            "echo dot",
            "cadeira gamer",
            "playstation 5",
            "monitor gamer",
            "ssd nvme",
        ]
        return trending[:limit]

    def search(self, keyword):

        products = []

        for i in range(10):

            old_price = randint(300, 5000)

            discount = randint(10, 70)

            price = round(old_price * (100 - discount) / 100, 2)

            products.append(

                Product(

                    title=f"{keyword.title()} Modelo {i+1}",

                    price=price,

                    old_price=old_price,

                    discount=discount,

                    image="",

                    url=f"https://produto.com/{quote_plus(keyword)}/{i}",

                    store="Shopee",

                    sold_count=randint(80, 5000),

                )

            )

        return products