from abc import ABC, abstractmethod
from csv import DictReader
from typing import Dict, Type
from inventory_report.product import Product
import json


class Importer(ABC):
    def __init__(self, path: str) -> None:
        self.path = path

    @abstractmethod
    def import_data(self) -> list[Product]:
        pass


class JsonImporter(Importer):
    def import_data(self) -> list[Product]:
        with open(self.path, "r") as file:
            data = json.load(file)
        products = [Product(**product) for product in data]
        return products


class CsvImporter(Importer):
    def import_data(self) -> list[Product]:
        with open(self.path) as file:
            data = DictReader(file)
            products = [Product(**product) for product in data]
        return products


# Não altere a variável abaixo

IMPORTERS: Dict[str, Type[Importer]] = {
    "json": JsonImporter,
    "csv": CsvImporter,
}
