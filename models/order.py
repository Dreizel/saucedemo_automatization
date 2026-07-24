from dataclasses import dataclass


@dataclass
class Order:
    payment: str
    shipping: str
    tax: str
    total: str
