from __future__ import annotations

import os
from pathlib import Path

from agent.models import Conversation
from agent.tools.evaluation import (
    ComparableOrder,
    ground_truth_from_conversation,
    normalize_ground_truth,
    normalize_order,
    normalize_order_warning,
    render_comparison_markdown,
)

def build_comparison_markdown() -> str:

    def render_details(ground_truth, extracted) -> str:
        lines = render_comparison_markdown(ground_truth, extracted).splitlines()[1:]
        return "\n".join(
            f"###{line}" if line.startswith("## ") else line
            for line in lines
        ).strip()

    conversations = list(
        Conversation.objects.prefetch_related(
            "ground_truth",
            "orders__items__product",
            "order_warnings",
        ).order_by("id")
    )
    if not conversations:
        return "# Comparaison vérité terrain / extraction\n\nAucune conversation en base.\n"

    sections = ["# Rapport de comparaison vérité terrain / extraction"]
    for conversation in conversations:
        sections.extend(["", f"## Conversation `{conversation.pk}`"])
        ground_truths = list(conversation.ground_truth.all())
        if not ground_truths:
            sections.extend(["", "Aucune vérité terrain associée à cette conversation."])
            continue

        orders = list(conversation.orders.all())
        warnings = list(conversation.order_warnings.all())
        if not orders and not warnings:
            sections.extend(["", "Aucun `Order` ni `OrderWarning` trouvé."])

        for ground_truth_record in ground_truths:
            ground_truth = normalize_ground_truth(
                ground_truth_from_conversation(ground_truth_record),
                conversation_id=str(conversation.pk),
                customer_id=conversation.customer_id,
            )
            sections.extend([
                "",
                f"### Vérité terrain `{ground_truth_record.pk}` "
                f"(scénario : {ground_truth_record.scenario}; "
                f"résultat attendu : {ground_truth_record.outcome})",
            ])

            if orders or warnings:
                for order in orders:
                    extracted = normalize_order(order)
                    sections.extend([
                        "",
                        f"#### Order `{order.pk}`",
                        "",
                        render_details(ground_truth, extracted),
                    ])
                for warning in warnings:
                    extracted = normalize_order_warning(warning)
                    resolved = (
                        f"; commande résolue `{warning.resolved_order_id}`"
                        if warning.resolved_order_id
                        else ""
                    )
                    sections.extend([
                        "",
                        f"#### OrderWarning `{warning.pk}` "
                        f"(état : {warning.state}{resolved})",
                        "",
                        render_details(ground_truth, extracted),
                    ])
            else:
                no_extraction = ComparableOrder(
                    conversation_id=str(conversation.pk),
                    source="none",
                )
                sections.extend([
                    "",
                    "#### Résultat d'extraction absent",
                    "",
                    render_details(ground_truth, no_extraction),
                ])

    return "\n".join(sections).rstrip() + "\n"


def generate_comparison_report(
    output_path: str | Path | None = None,
) -> Path:
    if output_path is None:
        project_root = Path(__file__).resolve().parents[2]
        output_path = project_root / "exports" / "comparaison.md"
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_comparison_markdown(), encoding="utf-8")
    return output_path


if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "message_reader.settings")
    import django

    django.setup()

    report_path = generate_comparison_report()
    print(f"Rapport Markdown généré : {report_path}")
