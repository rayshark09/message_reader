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

if __name__ == '__main__' :
    output_dir = "./exports"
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


        app = build_global_graph(
            schema_model=LLMConversationMessagesResponse,
            llmclient=client,
            add_data=True,
            add_product=True,
        )




        _ = app.invoke(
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
    except Exception as exc:
        logger.error("Le code a lévé une exception", exc_info=True)
        raise Exception("Le code a lévé une exception") 
