from services.ec_service import fetch_products
from services.formatter import format_product
from services.sheets_service import update_products


def main():
    print("EC商品データ取得を開始します")

    products = fetch_products()

    print(f"{len(products)}件の商品を取得しました")

    formatted_products = [
        format_product(product)
        for product in products
    ]

    update_products(formatted_products)

    print("Google Sheetsへの反映が完了しました")


if __name__ == "__main__":
    main()