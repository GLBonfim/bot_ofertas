from models.product import Product
from config import MAX_PRICE, MIN_DISCOUNT, MIN_SOLD_COUNT
from math import log1p


class ProductFilter:

    @staticmethod
    def is_good_deal(product: Product):
        return (
            product is not None
            and product.price > 0
            and product.price <= MAX_PRICE
            and product.discount >= MIN_DISCOUNT
            and product.sold_count >= MIN_SOLD_COUNT
        )

    @staticmethod
    def score(product: Product):
        popularity_score = min(log1p(max(product.sold_count, 0)) / log1p(10000), 1.0)
        discount_score = min(max(product.discount, 0) / 100, 1.0)
        return discount_score * 0.7 + popularity_score * 0.3

    @staticmethod
    def rank(products: list[Product]):
        valid = [product for product in products if ProductFilter.is_good_deal(product)]
        return sorted(valid, key=lambda p: (ProductFilter.score(p), p.discount, p.sold_count), reverse=True)

    @staticmethod
    def choose_best(products: list[Product]):
        ranked = ProductFilter.rank(products)
        if not ranked:
            return None

        return ranked[0]