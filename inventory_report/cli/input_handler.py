from typing import List
from inventory_report.importers import CsvImporter, JsonImporter
from inventory_report.inventory import Inventory
from inventory_report.reports.complete_report import CompleteReport

from inventory_report.reports.simple_report import SimpleReport


def verify_report_type(
    simple_report: SimpleReport,
    complete_report: CompleteReport,
    report_type: str,
) -> str:
    if report_type == "simple":
        report = simple_report.generate()

        return report

    elif report_type == "complete":
        report = complete_report.generate()

        return report

    else:
        raise ValueError("Report type is invalid.")


def process_report_request(file_paths: List[str], report_type: str) -> str:
    """
    Process the report given a list of file paths and a report type,
    and returns the result.
    """
    simple_report = SimpleReport()
    complete_report = CompleteReport()

    for file in file_paths:
        if file.endswith(".json"):
            data = JsonImporter(file).import_data()
            inventory = Inventory(data)

            simple_report.add_inventory(inventory)
            complete_report.add_inventory(inventory)

        elif file.endswith(".csv"):
            data = CsvImporter(file).import_data()
            inventory = Inventory(data)

            simple_report.add_inventory(inventory)
            complete_report.add_inventory(inventory)

    return verify_report_type(simple_report, complete_report, report_type)
