from product import product_details

def test_product_details():
    expected_output = {
        "product_Id": "p101",
        "product_name": "Laptop",
        "product_quantity": 5,
        "product_price": 95999.99
    }
    assert product_details("p101", "Laptop", 5, 95999.99) == expected_output