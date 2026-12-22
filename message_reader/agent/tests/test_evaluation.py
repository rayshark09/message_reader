import json
from decimal import Decimal

from django.test import SimpleTestCase

from agent.schema.resolution import MatchStatus, ResolvedItem
from agent.tools.evaluation import (
    ground_truth_from_conversation,
    normalize_ground_truth,
    normalize_order_warning,
    render_comparison_markdown,
)
from data_generator.models import ConversationGroundTruthModel
from data_generator.schema.process import OrderGroundTruth, OrderItemGroundTruth
from agent.models import OrderWarning


class EvaluationTests(SimpleTestCase):
    def test_ground_truth_from_conversation_model_rebuilds_original_schema(self):
        stored = ConversationGroundTruthModel(
            conversation_id="CONV-DB",
            customer_nom="Diop",
            customer_prenom="Awa",
            customer_phone="221775380192",
            customer_email="awa@example.com",
            customer_address="Dakar",
            total_amount=Decimal("3000.00"),
            order_ground_truth={
                "items": [
                    {
                        "product_id": "P-1",
                        "sku": "SKU-1",
                        "title": "Cafe",
                        "quantity": 2,
                        "unit_price": "1500.00",
                    }
                ]
            },
        )

        ground_truth = ground_truth_from_conversation(stored)

        self.assertIsInstance(ground_truth, OrderGroundTruth)
        self.assertEqual(ground_truth.customer_nom, "Diop")
        self.assertEqual(ground_truth.customer_address, "Dakar")
        self.assertEqual(ground_truth.items[0].product_id, "P-1")
        self.assertEqual(ground_truth.items[0].unit_price, Decimal("1500.00"))

    def test_ground_truth_from_conversation_model_falls_back_to_columns(self):
        stored = ConversationGroundTruthModel(
            conversation_id="CONV-DB",
            customer_nom="Fall",
            customer_prenom="Moussa",
            total_amount=Decimal("1000.00"),
            order_ground_truth={},
        )

        ground_truth = ground_truth_from_conversation(stored)

        self.assertEqual(ground_truth.customer_nom, "Fall")
        self.assertEqual(ground_truth.customer_prenom, "Moussa")
        self.assertEqual(ground_truth.total_amount, Decimal("1000.00"))

    def test_normalize_ground_truth_preserves_comparable_fields(self):
        ground_truth = OrderGroundTruth(
            customer_nom="Diop",
            customer_prenom="Awa",
            customer_phone="+221775380192",
            customer_email="awa@example.com",
            customer_address="Dakar",
            items=[
                OrderItemGroundTruth(
                    product_id="P-1",
                    sku="SKU-1",
                    title="Cafe",
                    quantity=2,
                    unit_price=Decimal("1500.00"),
                )
            ],
            total_amount=Decimal("3000.00"),
        )

        comparable = normalize_ground_truth(
            ground_truth,
            conversation_id="CONV-1",
            customer_id="C-1",
        )

        self.assertEqual(comparable.conversation_id, "CONV-1")
        self.assertEqual(comparable.customer_id, "C-1")
        self.assertEqual(comparable.items[0].sku, "SKU-1")
        self.assertEqual(comparable.items[0].quantity, 2)

    def test_normalize_warning_keeps_resolved_fields_and_missing_summary(self):
        warning = OrderWarning(
            conversation_id="CONV-2",
            partial_payload=json.dumps({
                "conversation_id": "CONV-2",
                "customer_id": None,
                "identity": {
                    "customer_nom": "Diop",
                    "customer_prenom": None,
                    "customer_phone": None,
                    "customer_email": None,
                    "customer_address": "Dakar",
                },
                "items": [
                    {
                        "product_mention": "une grande boite",
                        "product_description": "boite de cafe en grand format",
                        "quantity": None,
                        "product_sku": None,
                        "match_status": MatchStatus.AMBIGUOUS,
                        "candidates": ["SKU-1", "SKU-2"],
                    }
                ],
                "discount": "0",
                "issues": [
                    {"field": "customer_prenom", "reason": "missing"},
                    {"field": "items[0].quantity", "reason": "missing"},
                ],
            }),
            missing_fields=json.dumps(["customer_prenom", "items[0].quantity"]),
        )

        comparable = normalize_order_warning(warning)

        self.assertEqual(comparable.source, "order_warning")
        self.assertEqual(comparable.items[0].product_mention, "une grande boite")
        self.assertEqual(comparable.items[0].candidates, ["SKU-1", "SKU-2"])
        self.assertEqual(comparable.items[0].match_status, "ambiguous")
        self.assertEqual(comparable.missing_summary["customer_prenom"], ["missing"])

    def test_markdown_has_side_by_side_fields_and_missing_summary(self):
        ground_truth = OrderGroundTruth(
            customer_nom="Diop",
            customer_prenom="Awa",
            items=[
                OrderItemGroundTruth(
                    product_id="P-1",
                    sku="SKU-1",
                    title="Cafe",
                    quantity=1,
                    unit_price=Decimal("1500.00"),
                )
            ],
        )
        comparable_gt = normalize_ground_truth(ground_truth, conversation_id="CONV-3")
        warning = OrderWarning(
            conversation_id="CONV-3",
            partial_payload={
                "conversation_id": "CONV-3",
                "identity": {
                    "customer_nom": "Diop",
                    "customer_prenom": None,
                },
                "items": [
                    ResolvedItem(
                        product_mention="cafe",
                        quantity=None,
                        product_sku=None,
                        match_status=MatchStatus.NOT_FOUND,
                        candidates=[],
                    ).model_dump(mode="json")
                ],
                "issues": [
                    {"field": "customer_prenom", "reason": "missing"},
                ],
            },
            missing_fields=["customer_prenom"],
        )
        comparable_warning = normalize_order_warning(warning)

        markdown = render_comparison_markdown(comparable_gt, comparable_warning)

        self.assertIn("| Champ | Vérité terrain | Extraction |", markdown)
        self.assertIn("SKU-1", markdown)
        self.assertIn("## Champs incomplets", markdown)
        self.assertIn("customer_prenom", markdown)
