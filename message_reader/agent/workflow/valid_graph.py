import os
import logging
from pathlib import Path
import pytest
import sys
from types import SimpleNamespace
from typing import Literal
from dotenv import load_dotenv

import django

# PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
# if str(PROJECT_ROOT) not in sys.path:
#     sys.path.insert(0, str(PROJECT_ROOT))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "message_reader.settings")

django.setup()

from agent.models import Conversation

from agent.workflow.graph import run_graph_batch, build_graph

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
env_path = Path(__file__).resolve().parent.parent.parent.parent / ".env"
load_dotenv(dotenv_path=env_path)


logger = logging.getLogger(__name__)

SDK = os.environ.get("SDK")
FULL_RUN_STEPS = [
    "load_conversation", "load_catalogue", "extract", "resolve", "triage", "write_order", "finalize",
]

if __name__ == '__main__' :
    try:
        if SDK=="genai":
            model = os.environ.get("GMODEL", "")
            if model == "":
                logger.error("Le model n'est pas défini", exc_info=True)
                raise ValueError("Le model e n'est pas défini")
            
            client = ChatGoogleGenerativeAI(api_key=os.environ.get("GOOGLE_API_KEY"),
                                            model=model)
        else:
            model = os.environ.get("OMODEL", "")
            if model == "":
                logger.error("Le model n'est pas défini", exc_info=True)
                raise ValueError("Le modele n'est pas défini")
            
            client = ChatOpenAI(api_key=os.environ.get("XAI_API_KEY"),
                base_url=os.environ.get("BASE_URL"), model=model)

    except Exception as exc:
        logger.error("Le client LLM n'a pas pu être créé", exc_info=True)
        raise Exception("Le client LLM n'a pas pu être créé")
    graph = build_graph()

    convs = list(Conversation.objects.order_by("created_at")[:4])

    input = [{
        "conversation_id": conv.id,
        "begin_at_message_id": conv.last_processed_message.id 
        if conv.last_processed_message else None,
        "resolver_model": model, "extractor_model":model 
        } for conv in convs]
    
    outs = run_graph_batch(
        graph=graph,
        input=input,
        extractor_llmclient=client,
        resolver_llmclient=client,
    )

    for out in outs:
        print(out, "\n")
