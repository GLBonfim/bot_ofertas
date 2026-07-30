from dataclasses import dataclass


@dataclass
class Product:
    title: str
    price: float
    old_price: float
    discount: int
    image: str
    url: str
    store: str
    sold_count: int = 0