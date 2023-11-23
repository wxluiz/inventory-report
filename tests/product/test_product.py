from inventory_report.product import Product


def test_create_product() -> None:
    product = Product(
        "1", "iphone", "apple", "2023", "2028", "0107", "store in anywhere"
    )

    assert product.id == "1"
    assert product.product_name == "iphone"
    assert product.company_name == "apple"
    assert product.manufacturing_date == "2023"
    assert product.expiration_date == "2028"
    assert product.serial_number == "0107"
    assert product.storage_instructions == "store in anywhere"
