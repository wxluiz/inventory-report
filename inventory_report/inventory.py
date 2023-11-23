from typing import Optional
from inventory_report.product import Product


class Inventory:
    def __init__(self, data: Optional[list[Product]] = None) -> None:
        if data:
            self._data = data
        else:
            self._data = []

    def add_data(self, data: list[Product]):
        self._data.extend(data)

    @property
    def data(self):
        return self._data
