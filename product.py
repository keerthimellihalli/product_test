def product_details(product_id, name, quantity, price):
    result = (
        f"product ID:{product_id}\n"
        f"product name:{name}\n"
        f"product quantity:{quantity}\n"
        f"product price:{price}\n"
    )
    return result

if __name__ == "__main__":
    print(product_details(101, "Laptop", 5, 95999.99))
    