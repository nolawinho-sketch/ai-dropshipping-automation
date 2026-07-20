from __future__ import annotations

import csv
import json
from pathlib import Path


class DropshippingAgent:
    """Simple AI-style helper for dropshipping content generation and business planning."""

    def generate_product_description(self, product_name: str, niche: str, features: list[str]) -> str:
        feature_text = ", ".join(features)
        return (
            f"{product_name} is a standout choice for the {niche} niche. "
            f"Designed for convenience and performance, it combines {feature_text} "
            f"into one compact solution that shoppers will love."
        )

    def generate_marketing_copy(self, product_name: str, audience: str, benefit: str) -> str:
        return (
            f"Meet {product_name}, the perfect pick for {audience}. "
            f"It helps customers {benefit} with ease and confidence. "
            f"Shop now and upgrade your routine today!"
        )

    def generate_product_idea(self, niche: str, audience: str, trend_hint: str) -> str:
        return (
            f"A promising {trend_hint} product idea for the {niche} niche is a compact solution "
            f"built for {audience}. Focus on convenience, affordability, and a clear problem-solution message."
        )

    def generate_business_summary(self, niche: str, audience: str) -> str:
        return (
            f"Business launch plan for {niche} audience {audience}:\n"
            "- Product research: identify pain points and validate demand\n"
            "- Supplier sourcing: compare pricing, shipping speed, and quality\n"
            "- Marketing: create short-form ads, email flows, and content hooks\n"
            "- Operations: track orders, customer support, and profit margins"
        )

    def evaluate_supplier(self, price: float, shipping_days: int, rating: float) -> dict[str, object]:
        score = 100
        score -= min(price * 2.5, 40)
        score -= min(shipping_days * 3, 30)
        score += min(rating * 8, 20)
        score = max(0, min(100, int(score)))
        if score >= 70:
            notes = (
                f"Supplier score {score}: price is reasonable, shipping is manageable, and rating is strong."
            )
        else:
            notes = (
                f"Supplier score {score}: price, delivery, or rating may hurt margins, so negotiate before ordering."
            )
        return {"score": score, "notes": notes}

    def generate_ad_copy(self, platform: str, offer: str) -> str:
        return (
            f"Run a {platform} campaign highlighting this limited-time offer: {offer}. "
            f"Use a hook around convenience, savings, and urgency to drive clicks."
        )

    def generate_research_report(self, niche: str, audience: str, target_price: float, estimated_cost: float) -> dict[str, object]:
        margin = target_price - estimated_cost
        score = min(100, max(0, int((margin / max(target_price, 1)) * 100)))
        recommendation = (
            "Recommend proceeding because the projected margin looks healthy."
            if margin >= 10
            else "Recommend caution because the margin is too thin for a reliable launch."
        )
        return {
            "niche": niche,
            "audience": audience,
            "estimated_margin": round(margin, 2),
            "opportunity_score": score,
            "recommendation": recommendation,
        }

    def export_products_to_csv(self, file_path: str | Path, records: list[dict[str, object]]) -> None:
        path = Path(file_path)
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=["name", "niche", "price"])
            writer.writeheader()
            writer.writerows(records)

    def save_products(self, file_path: str | Path, records: list[dict[str, object]]) -> None:
        path = Path(file_path)
        with path.open("w", encoding="utf-8") as handle:
            json.dump(records, handle, indent=2)

    def load_products(self, file_path: str | Path) -> list[dict[str, object]]:
        path = Path(file_path)
        if not path.exists():
            return []
        with path.open(encoding="utf-8") as handle:
            return json.load(handle)

    def search_aliexpress_products(self, query: str, limit: int = 5) -> list[dict[str, object]]:
        fake_results = [
            {"name": f"{query.title()} Compact Edition", "price": 12.99, "url": "https://aliexpress.com/item/1"},
            {"name": f"{query.title()} Travel Pack", "price": 15.49, "url": "https://aliexpress.com/item/2"},
        ]
        return fake_results[:limit]

    def create_shopify_product(self, name: str, price: float, description: str) -> dict[str, object]:
        return {
            "title": name,
            "body_html": f"<p>{description}</p>",
            "variants": [{"price": f"{price:.2f}", "sku": f"{name.lower().replace(' ', '-')}-001"}],
        }

    def build_product_launch_package(
        self,
        name: str,
        niche: str,
        audience: str,
        trend_hint: str,
        price: float,
        shipping_days: int,
        rating: float,
        platform: str,
        offer: str,
    ) -> dict[str, object]:
        description = self.generate_product_description(name, niche, ["compact design", "travel ready", "easy setup"])
        idea = self.generate_product_idea(niche, audience, trend_hint)
        research = self.generate_research_report(niche, audience, target_price=price * 1.8, estimated_cost=price)
        supplier = self.evaluate_supplier(price, shipping_days, rating)
        ad_copy = self.generate_ad_copy(platform, offer)
        payload = self.create_shopify_product(name, price, description)
        return {
            "name": name,
            "idea": idea,
            "description": description,
            "research": research,
            "supplier": supplier,
            "ad_copy": ad_copy,
            "shopify_payload": payload,
        }
