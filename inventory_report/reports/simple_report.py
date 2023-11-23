from datetime import date
from inventory_report.inventory import Inventory
from inventory_report.reports.report import Report


class SimpleReport(Report):
    def __init__(self):
        self.inventories = []

    def add_inventory(self, inventory: Inventory):
        self.inventories.append(inventory)

    def generate(self):
        company = self.get_company()
        expiration = self.get_expiration()
        manufacturing = self.get_manufacturing()

        return (
            f"Oldest manufacturing date: {manufacturing}\n"
            f"Closest expiration date: {expiration}\n"
            f"Company with the largest inventory: {company}"
        )

    def get_company(self):
        companies = []
        for inventory in self.inventories:
            for product in inventory.data:
                companies.append(product.company_name)
        company_max = max(companies, key=companies.count)
        return company_max

    def get_expiration(self):
        max_date = "9999-99-99"

        for inventory in self.inventories:
            for product in inventory.data:
                if (
                    product.expiration_date >= str(date.today())
                    and product.expiration_date < max_date
                ):
                    max_date = product.expiration_date

        return max_date

    def get_manufacturing(self):
        max_date = "9999-99-99"

        for inventory in self.inventories:
            for product in inventory.data:
                if product.manufacturing_date < max_date:
                    max_date = product.manufacturing_date

        return max_date
