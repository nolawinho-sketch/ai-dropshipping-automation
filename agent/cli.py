from __future__ import annotations

import argparse
from pathlib import Path

from agent.core import DropshippingAgent


def main() -> None:
    parser = argparse.ArgumentParser(description="AI dropshipping business starter")
    parser.add_argument("--niche", default="fitness", help="Target niche")
    parser.add_argument("--audience", default="busy professionals", help="Main customer audience")
    parser.add_argument("--product", default="Portable Blender", help="Product name")
    parser.add_argument("--trend", default="portable", help="Trend hint for product idea")
    parser.add_argument("--price", type=float, default=12.5, help="Supplier unit price")
    parser.add_argument("--shipping-days", type=int, default=7, help="Supplier shipping days")
    parser.add_argument("--rating", type=float, default=4.7, help="Supplier rating")
    parser.add_argument("--platform", default="TikTok", help="Marketing platform")
    parser.add_argument("--offer", default="free shipping", help="Promotion offer")
    parser.add_argument("--db", default="products.json", help="Path to the local products database")
    parser.add_argument("--save-product", action="store_true", help="Save the current product to the database")
    parser.add_argument("--list-products", action="store_true", help="List saved products from the database")
    parser.add_argument("--export-csv", help="Export saved products to a CSV file")
    parser.add_argument("--aliexpress-query", help="Search AliExpress for a product query")
    parser.add_argument("--shopify-create", action="store_true", help="Create a Shopify product payload for the current product")
    parser.add_argument("--launch-package", action="store_true", help="Generate a full product launch package")
    args = parser.parse_args()

    agent = DropshippingAgent()
    db_path = Path(args.db)

    if args.list_products:
        products = agent.load_products(db_path)
        if not products:
            print("No saved products yet.")
        else:
            for product in products:
                print(f"- {product['name']} | niche={product['niche']} | price={product['price']}")
        return

    if args.export_csv:
        products = agent.load_products(db_path)
        export_path = Path(args.export_csv)
        agent.export_products_to_csv(export_path, products)
        print(f"Exported {len(products)} products to {export_path}")
        return

    if args.aliexpress_query:
        results = agent.search_aliexpress_products(args.aliexpress_query, limit=2)
        print("AliExpress matches:")
        for item in results:
            print(f"- {item['name']} | ${item['price']} | {item['url']}")
        return

    if args.shopify_create:
        payload = agent.create_shopify_product(args.product, args.price, agent.generate_product_description(args.product, args.niche, ["compact design", "travel ready"]))
        print("Shopify product payload:")
        print(payload)
        return

    if args.launch_package:
        package = agent.build_product_launch_package(
            name=args.product,
            niche=args.niche,
            audience=args.audience,
            trend_hint=args.trend,
            price=args.price,
            shipping_days=args.shipping_days,
            rating=args.rating,
            platform=args.platform,
            offer=args.offer,
        )
        print("Launch package:")
        print(f"Idea: {package['idea']}")
        print(f"Description: {package['description']}")
        print(f"Research: margin={package['research']['estimated_margin']}, score={package['research']['opportunity_score']}")
        print(f"Supplier: score={package['supplier']['score']}")
        print(f"Ad copy: {package['ad_copy']}")
        print(f"Shopify payload: {package['shopify_payload']}")
        return

    print("Product idea:")
    print(agent.generate_product_idea(args.niche, args.audience, args.trend))
    print()
    print("Product description:")
    print(
        agent.generate_product_description(
            args.product,
            args.niche,
            ["USB-C charging", "compact design", "quiet motor"],
        )
    )
    print()
    print("Business summary:")
    print(agent.generate_business_summary(args.niche, args.audience))
    print()
    print("Supplier evaluation:")
    supplier = agent.evaluate_supplier(args.price, args.shipping_days, args.rating)
    print(f"Score: {supplier['score']}")
    print(supplier["notes"])
    print()
    print("Ad copy:")
    print(agent.generate_ad_copy(args.platform, args.offer))

    if args.save_product:
        record = {"name": args.product, "niche": args.niche, "price": args.price}
        existing = agent.load_products(db_path)
        existing.append(record)
        agent.save_products(db_path, existing)
        print()
        print(f"Saved product to {db_path}")


if __name__ == "__main__":
    main()
