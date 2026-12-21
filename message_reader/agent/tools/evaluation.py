from __future__ import annotations

import json
from decimal import Decimal
from typing import Any, Iterable

from pydantic import BaseModel, ConfigDict, Field

from agent.models import Order, OrderWarning
from data_generator.models import ConversationGroundTruthModel
from data_generator.schema.process import OrderGroundTruth, OrderItemGroundTruth


class _Base(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class ComparableItem(_Base):
    product_id: str | None = None
    sku: str | None = None
    title: str | None = None
    unit_price: Decimal | None = None
    product_mention: str | None = None
    product_description: str | None = None
    quantity: int | None = None
    product_sku: str | None = None
    match_status: str | None = None
    candidates: list[str] = Field(default_factory=list)


class ComparableOrder(_Base):
    conversation_id: str
    customer_id: str | None = None
    customer_nom: str | None = None
    customer_prenom: str | None = None
    customer_phone: str | None = None
    customer_email: str | None = None
    customer_address: str | None = None
    items: list[ComparableItem] = Field(default_factory=list)
    total_amount: Decimal | None = None
    discount: Decimal | None = None
    status: str | None = None
    cancel_reason: str | None = None
    missing_fields: list[str] = Field(default_factory=list)
    missing_summary: dict[str, list[str]] = Field(default_factory=dict)
    issues: list[dict[str, str]] = Field(default_factory=list)
    source: str


def _decimal(value: Any) -> Decimal | None:
    if value is None:
        return None
    if isinstance(value, Decimal):
        return value
    try:
        return Decimal(str(value))
    except (ArithmeticError, TypeError, ValueError):
        return None


def _decode_json_field(value: Any) -> Any:
    return json.loads(value) if isinstance(value, str) else value


def ground_truth_from_conversation(
    conversation_ground_truth: ConversationGroundTruthModel,
) -> OrderGroundTruth:
    payload = conversation_ground_truth.order_ground_truth
    payload = dict(payload) if isinstance(payload, dict) else {}
    fallbacks = {
        "customer_nom": conversation_ground_truth.customer_nom,
        "customer_prenom": conversation_ground_truth.customer_prenom,
        "customer_phone": conversation_ground_truth.customer_phone,
        "customer_email": conversation_ground_truth.customer_email,
        "customer_address": conversation_ground_truth.customer_address,
        "total_amount": conversation_ground_truth.total_amount,
        "items": [],
    }
    for field, value in fallbacks.items():
        payload.setdefault(field, value)
    if isinstance(payload.get("items"), list):
        payload["items"] = [
            OrderItemGroundTruth.model_validate(item) if isinstance(item, dict) else item
            for item in payload["items"]
        ]
    return OrderGroundTruth.model_validate(payload)


def normalize_ground_truth(
    ground_truth: OrderGroundTruth,
    *,
    conversation_id: str,
    customer_id: str | None = None,
) -> ComparableOrder:
    items = []
    for item in ground_truth.items:
        if hasattr(item, "model_dump"):
            items.append(ComparableItem.model_validate(item.model_dump(mode="json")))
        elif isinstance(item, dict):
            items.append(ComparableItem.model_validate({
                key: value
                for key, value in item.items()
                if key in ComparableItem.model_fields
            }))
        else:
            items.append(ComparableItem())
    return ComparableOrder(
        conversation_id=conversation_id,
        customer_id=customer_id,
        customer_nom=ground_truth.customer_nom,
        customer_prenom=ground_truth.customer_prenom,
        customer_phone=ground_truth.customer_phone,
        customer_email=ground_truth.customer_email,
        customer_address=ground_truth.customer_address,
        items=items,
        total_amount=ground_truth.total_amount,
        source="ground_truth",
    )


def normalize_order(order: Order) -> ComparableOrder:
    items = [
        ComparableItem(
            product_id=item.product_id,
            sku=item.product.sku,
            title=item.product.title,
            unit_price=item.unit_price,
            quantity=item.quantity,
            product_sku=item.product.sku,
            match_status="matched",
            candidates=[],
        )
        for item in order.items.select_related("product").all()
    ]
    return ComparableOrder(
        conversation_id=order.conversation_id,
        customer_id=order.customer_id,
        customer_nom=order.customer_nom,
        customer_prenom=order.customer_prenom,
        customer_phone=order.customer_phone or None,
        customer_email=order.customer_email or None,
        customer_address=order.customer_address or None,
        items=items,
        total_amount=order.total_amount,
        discount=order.discount,
        status=order.status,
        cancel_reason=order.cancel_reason or None,
        source="order",
    )


def normalize_order_warning(warning: OrderWarning) -> ComparableOrder:
    payload = _decode_json_field(warning.partial_payload)
    if payload is None:
        payload = {}
    if not isinstance(payload, dict):
        raise ValueError("OrderWarning.partial_payload doit contenir un objet JSON.")
    identity = payload.get("identity")
    identity = identity if isinstance(identity, dict) else {}
    items = [
        ComparableItem.model_validate(item)
        for item in payload.get("items", [])
        if isinstance(item, dict)
    ]
    raw_missing_fields = _decode_json_field(warning.missing_fields)
    if raw_missing_fields is None:
        raw_missing_fields = []
    if not isinstance(raw_missing_fields, list):
        raise ValueError("OrderWarning.missing_fields doit contenir une liste JSON.")
    missing_fields = [str(field) for field in raw_missing_fields]
    raw_issues = payload.get("issues", [])
    issues = [
        {"field": str(issue["field"]), "reason": str(issue["reason"])}
        for issue in raw_issues
        if isinstance(issue, dict) and "field" in issue and "reason" in issue
    ]
    missing_summary: dict[str, list[str]] = {}
    for issue in issues:
        missing_summary.setdefault(issue["field"], []).append(issue["reason"])

    return ComparableOrder(
        conversation_id=str(payload.get("conversation_id") or warning.conversation_id),
        customer_id=payload.get("customer_id"),
        customer_nom=identity.get("customer_nom"),
        customer_prenom=identity.get("customer_prenom"),
        customer_phone=identity.get("customer_phone"),
        customer_email=identity.get("customer_email"),
        customer_address=identity.get("customer_address"),
        items=items,
        total_amount=_decimal(payload.get("total_amount")),
        discount=_decimal(payload.get("discount")),
        status=payload.get("status"),
        cancel_reason=payload.get("cancel_reason"),
        missing_fields=missing_fields,
        missing_summary=missing_summary,
        issues=issues,
        source="order_warning",
    )


def _display(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        return ", ".join(str(item) for item in value)
    return str(value)


def _table(headers: Iterable[str], rows: Iterable[Iterable[Any]]) -> list[str]:
    headers = list(headers)
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(_display(value).replace("|", "\\|") for value in row) + " |")
    return lines


def render_comparison_markdown(
    ground_truth: ComparableOrder,
    extracted: ComparableOrder,
) -> str:
    lines = [
        "# Comparaison vérité terrain / extraction",
        "",
        "## Identifiants",
        "",
    ]
    lines.extend(_table(
        ["Champ", "Vérité terrain", "Extraction"],
        [
            ("conversation_id", ground_truth.conversation_id, extracted.conversation_id),
            ("customer_id", ground_truth.customer_id, extracted.customer_id),
        ],
    ))

    lines.extend(["", "## Champs de commande", ""])
    field_names = [
        ("customer_nom", "Nom"),
        ("customer_prenom", "Prénom"),
        ("customer_phone", "Téléphone"),
        ("customer_email", "Email"),
        ("customer_address", "Adresse"),
        ("total_amount", "Montant total"),
        ("discount", "Remise"),
        ("status", "Statut"),
        ("cancel_reason", "Motif d'annulation"),
    ]
    lines.extend(_table(
        ["Champ", "Vérité terrain", "Extraction"],
        [
            (label, getattr(ground_truth, field), getattr(extracted, field))
            for field, label in field_names
        ],
    ))

    lines.extend(["", "## Articles", ""])
    gt_items = ground_truth.items
    extracted_items = extracted.items
    item_count = max(len(gt_items), len(extracted_items))
    item_rows: list[list[Any]] = []
    for index in range(item_count):
        gt_item = gt_items[index] if index < len(gt_items) else None
        extracted_item = extracted_items[index] if index < len(extracted_items) else None
        item_rows.extend([
            (f"article {index + 1} - product_id", gt_item.product_id if gt_item else None,
             extracted_item.product_id if extracted_item else None),
            (f"article {index + 1} - sku", gt_item.sku if gt_item else None,
             extracted_item.sku if extracted_item else extracted_item.product_sku if extracted_item else None),
            (f"article {index + 1} - title", gt_item.title if gt_item else None,
             extracted_item.title if extracted_item else None),
            (f"article {index + 1} - product_sku", gt_item.sku if gt_item else None,
             extracted_item.product_sku if extracted_item else None),
            (f"article {index + 1} - quantity", gt_item.quantity if gt_item else None,
             extracted_item.quantity if extracted_item else None),
            (f"article {index + 1} - unit_price", gt_item.unit_price if gt_item else None,
             extracted_item.unit_price if extracted_item else None),
            (f"article {index + 1} - product_mention", None,
             extracted_item.product_mention if extracted_item else None),
            (f"article {index + 1} - product_description", None,
             extracted_item.product_description if extracted_item else None),
            (f"article {index + 1} - match_status", None,
             extracted_item.match_status if extracted_item else None),
            (f"article {index + 1} - candidates", None,
             extracted_item.candidates if extracted_item else None),
        ])
    lines.extend(_table(["Champ", "Vérité terrain", "Extraction"], item_rows))

    if extracted.source == "order_warning":
        lines.extend(["", "## Champs incomplets", ""])
        if extracted.missing_fields:
            lines.extend(_table(
                ["Champ", "Raisons"],
                [
                    (field, ", ".join(extracted.missing_summary.get(field, [])))
                    for field in extracted.missing_fields
                ],
            ))
        else:
            lines.append("Aucun champ incomplet renseigné.")

    return "\n".join(lines).rstrip() + "\n"
