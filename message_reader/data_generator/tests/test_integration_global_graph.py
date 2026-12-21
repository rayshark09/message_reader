import os
import logging
from pathlib import Path
import pytest
from typing import Literal
from dotenv import load_dotenv

from data_generator.utils.all_process_graph import build_global_graph
from data_generator.schema.process import LLMConversationMessagesResponse

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
env_path = Path(__file__).resolve().parent.parent.parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

logger = logging.getLogger(__name__)
SDK: Literal["genai", "openai"]=os.environ.get("SDK")

@pytest.mark.django_db(transaction=True)
def test_global_graph_integration_single_item(tmp_path: Path):
    output_dir = tmp_path / "exports"
    client = None
    model = ""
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

    app = build_global_graph(
        schema_model=LLMConversationMessagesResponse,
        llmclient=client,
        add_data=True,
        add_product=True,
    )

    final_state = app.invoke(
        {
            "nb_customers": 1,
            "nb_employees": 1,
            "nb_visitors": 1,
            "nb_conversations": 1,
            "nb_products": 1,
            "max_llm_retries": 1,
            "max_workers": 1,
            "output_dir": str(output_dir),
            "seed": 42,
        }
    )


    assert final_state.get("actors_ok") is True
    assert final_state.get("identities_ok") is True
    assert final_state.get("catalog_ok") is True
    assert final_state.get("conversations_ok") is True
    assert final_state.get("messages_ok") is True
    assert final_state.get("error_step") is None
    assert output_dir.exists()
    assert any(output_dir.rglob("*.csv"))