from agent.core import DropshippingAgent


def test_generate_product_description_contains_product_name_and_features():
    agent = DropshippingAgent()
    description = agent.generate_product_description(
        product_name="Portable Blender",
        niche="fitness",
        features=["USB-C charging", "500ml capacity", "quiet motor"],
    )

    assert "Portable Blender" in description
    assert "USB-C charging" in description
    assert "fitness" in description.lower()


def test_generate_marketing_copy_mentions_benefits_and_call_to_action():
    agent = DropshippingAgent()
    copy = agent.generate_marketing_copy(
        product_name="Portable Blender",
        audience="busy professionals",
        benefit="blend smoothies anywhere",
    )

    assert "Portable Blender" in copy
    assert "busy professionals" in copy
    assert "blend smoothies anywhere" in copy
    assert "Shop now" in copy


def test_generate_product_idea_includes_niche_and_audience():
    agent = DropshippingAgent()
    idea = agent.generate_product_idea(
        niche="fitness",
        audience="busy professionals",
        trend_hint="portable",
    )

    assert "fitness" in idea.lower()
    assert "busy professionals" in idea.lower()
    assert "portable" in idea.lower()


def test_generate_business_summary_lists_operational_steps():
    agent = DropshippingAgent()
    summary = agent.generate_business_summary(niche="fitness", audience="busy professionals")

    assert "Product research" in summary
    assert "Supplier sourcing" in summary
    assert "Marketing" in summary


def test_evaluate_supplier_returns_score_and_notes():
    agent = DropshippingAgent()
    evaluation = agent.evaluate_supplier(price=12.5, shipping_days=7, rating=4.7)

    assert evaluation["score"] >= 0
    assert evaluation["score"] <= 100
    assert "rating" in evaluation["notes"].lower()


def test_generate_ad_copy_mentions_platform_and_offer():
    agent = DropshippingAgent()
    ad_copy = agent.generate_ad_copy(platform="TikTok", offer="free shipping")

    assert "TikTok" in ad_copy
    assert "free shipping" in ad_copy


def test_generate_research_report_includes_margin_and_recommendation():
    agent = DropshippingAgent()
    report = agent.generate_research_report(
        niche="fitness",
        audience="busy professionals",
        target_price=29.99,
        estimated_cost=12.5,
    )

    assert report["opportunity_score"] >= 0
    assert report["opportunity_score"] <= 100
    assert report["estimated_margin"] > 0
    assert "recommend" in report["recommendation"].lower()


def test_export_products_to_csv_creates_file(tmp_path):
    agent = DropshippingAgent()
    csv_path = tmp_path / "products.csv"
    records = [{"name": "Portable Blender", "niche": "fitness", "price": 29.99}]

    agent.export_products_to_csv(csv_path, records)

    assert csv_path.exists()
    assert "Portable Blender" in csv_path.read_text()


def test_save_and_load_products_from_json(tmp_path):
    agent = DropshippingAgent()
    db_path = tmp_path / "products.json"
    records = [{"name": "Portable Blender", "niche": "fitness", "price": 29.99}]

    agent.save_products(db_path, records)
    loaded = agent.load_products(db_path)

    assert loaded[0]["name"] == "Portable Blender"
    assert loaded[0]["price"] == 29.99


def test_export_products_to_csv_from_db(tmp_path):
    agent = DropshippingAgent()
    db_path = tmp_path / "products.json"
    csv_path = tmp_path / "products.csv"
    agent.save_products(db_path, [{"name": "Portable Blender", "niche": "fitness", "price": 29.99}])

    agent.export_products_to_csv(csv_path, agent.load_products(db_path))

    assert csv_path.exists()
    assert "Portable Blender" in csv_path.read_text()


def test_build_product_launch_package_includes_all_assets():
    agent = DropshippingAgent()
    package = agent.build_product_launch_package(
        name="Portable Blender",
        niche="fitness",
        audience="busy professionals",
        trend_hint="portable",
        price=29.99,
        shipping_days=7,
        rating=4.7,
        platform="TikTok",
        offer="free shipping",
    )

    assert package["idea"]
    assert package["research"]["estimated_margin"] > 0
    assert package["supplier"]["score"] >= 0
    assert "TikTok" in package["ad_copy"]
    assert package["shopify_payload"]["title"] == "Portable Blender"


def test_search_aliexpress_products_returns_results():
    agent = DropshippingAgent()
    results = agent.search_aliexpress_products("portable blender", limit=2)

    assert len(results) <= 2
    assert results[0]["name"]
    assert results[0]["price"] >= 0


def test_create_shopify_product_returns_payload():
    agent = DropshippingAgent()
    payload = agent.create_shopify_product(
        name="Portable Blender",
        price=29.99,
        description="Compact blender for travel and office use",
    )

    assert payload["title"] == "Portable Blender"
    assert payload["variants"][0]["price"] == "29.99"
