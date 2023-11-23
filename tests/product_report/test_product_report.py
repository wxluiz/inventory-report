from inventory_report.product import Product


def test_product_report() -> None:
    product = Product(
        "1",
        "iphone",
        "apple",
        "01-05-2023",
        "02-06-2028",
        "0107",
        "store in anywhere",
    )

    assert (
        str(product) == "The product 1 - iphone "
        "with serial number 0107 "
        "manufactured on 01-05-2023 "
        "by the company apple "
        "valid until 02-06-2028 "
        "must be stored according to the following instructions: "
        "store in anywhere."
    )
