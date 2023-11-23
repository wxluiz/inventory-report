from inventory_report.reports.simple_report import SimpleReport


class CompleteReport(SimpleReport):
    def generate(self) -> str:
        report_super = super().generate()

        get_products = []

        for inventory in self.inventories:
            get_products.extend(inventory.data)

        get_company = {}

        for product in get_products:
            get_company[product.company_name] = (
                get_company.get(product.company_name, 0) + 1
            )

        stocked_products = "\nStocked products by company:\n"

        for company, stocked in get_company.items():
            stocked_products += f"- {company}: {stocked}\n"

        return f"{report_super}{stocked_products}"
