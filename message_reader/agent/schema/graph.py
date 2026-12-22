
from __future__ import annotations

import operator
from datetime import datetime, timezone
from typing import Annotated, Literal, TypedDict
from openai import OpenAI

from pydantic import BaseModel, ConfigDict, Field, model_validator

from agent.schema.extraction import ExtractionResult
from agent.schema.resolution import (MatchStatus, OrderCandidate, TriageResult)
from agent.schema.tools import ( ConversationView, CreateOrderOutput, ItemResolution,
                CreateOrderWarningOutput, ErrorCode, ProductView, WorkflowReply)


class _Base(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


# ===========================================================================
# Sortie du LLM à l'étape de résolution : des décisions, pas des données
# ===========================================================================



# ===========================================================================
# Trace et erreurs (techniques : jamais de contenu de conversation)
# ===========================================================================
class StepTrace(_Base):
    step: str
    outcome: Literal["ok", "noop", "error", "skipped"]
    at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    detail: str = ""


class StepError(_Base):
    step: str
    code: ErrorCode
    message: str
    retryable: bool = False


# ===========================================================================
# État
# ===========================================================================
class WorkflowInput(TypedDict):
    conversation_id: str
    begin_at_message_id: str | None
    extractor_model: str
    resolver_model: str


class WorkflowOutput(TypedDict):
    reply: WorkflowReply
    trace: list[StepTrace]
    errors: list[StepError]


class WorkflowState(TypedDict, total=False):
    conversation_id: str
    begin_at_message_id: str | None
    last_processed_message_id: str | None # écris lors de load conversation
    conversation: ConversationView | None # écris lors de load conversation
    catalogue: list[ProductView] | None # lors de load catalog
    extractor_model: str
    resolver_model: str
    extraction: ExtractionResult | None # écris lors de l'extract
    resolutions: list[ItemResolution] | None # écris lors de la résolution
    candidate: OrderCandidate | None # écris lors de la résolution
    triage: TriageResult | None # à la sortie triage
    order: CreateOrderOutput | None 
    warning: CreateOrderWarningOutput | None
    reply: WorkflowReply | None # si erreur ou si ok
    trace: Annotated[list[StepTrace], operator.add] # à chaque étape
    errors: Annotated[list[StepError], operator.add] # si erreur


WRITERS = {
    "conversation": "load_conversation",
    "catalogue": "load_catalogue",
    "extraction": "extract",
    "resolutions": "resolve",
    "candidate": "resolve",
    "triage": "triage",
    "order": "write_order",
    "warning": "write_warning",
    "reply": "finalize (ou toute étape qui termine le run plus tôt)",
}


