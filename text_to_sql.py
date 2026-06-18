import os
from openai import AzureOpenAI
from vanna.legacy.openai import OpenAI_Chat
from vanna.legacy.chromadb import ChromaDB_VectorStore
from vanna.legacy.azuresearch import AzureAISearch_VectorStore
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv

load_dotenv()

token_provider = get_bearer_token_provider(DefaultAzureCredential(), "https://cognitiveservices.azure.com/.default")

client = AzureOpenAI(
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    azure_ad_token_provider=token_provider
)

class TextToSQL(ChromaDB_VectorStore, OpenAI_Chat):
    def __init__(self, client=None, config=None):
        ChromaDB_VectorStore.__init__(self, config=config)
        OpenAI_Chat.__init__(self, client=client, config=config)

class AzureTextToSQL(AzureAISearch_VectorStore, OpenAI_Chat):
    def __init__(self, client=None, config=None):
        AzureAISearch_VectorStore.__init__(self, config=config)
        OpenAI_Chat.__init__(self, client=client, config=config)


def initalise_agent(use_azure=False):
    if use_azure:
        return AzureTextToSQL(
            client=client,
            config={
                'model': 'gpt-5.4-mini',
                'azure_search_endpoint': 'https://my-sql-agent-search.search.windows.net',# todo need to create this
                'index_name': 'text-sql-knowledge',
            }
        )
    else:
        return TextToSQL(
            client=client,
            config={
                'model': 'gpt-5.4-mini',
                'path': './azd_local_chroma'  # Completely free local storage
            }
        )




def train_text_to_sql(use_dummy=False, use_azure=False):
    model = initalise_agent(use_azure=use_azure)
    if use_dummy:
        db_file = "company_store.db"
        if not os.path.exists(db_file):
            from  dummy_db import build_dummy_database
            build_dummy_database()


        model.connect_to_sqlite(db_file)

        # 💡 Check if Vanna already has training data stored locally
        existing_training = model.get_training_data()

        # Only train if the local vector storage is completely empty
        if existing_training.empty:
            print("🏋️‍♂️ No training data found. Training Vanna model...")
            df_ddl = model.run_sql("SELECT type, sql FROM sqlite_master WHERE sql is not null")
            for ddl in df_ddl['sql'].to_list():
                model.train(ddl=ddl)
        else:
            print("🚀 Local training cache found! Skipping training step.")

        return model
    else:
        return "need to set up training in azure"

# model = train_text_to_sql(use_azure=False, use_dummy=True)
# # print(model.ask("Who is the highest paid person in Engineering and what is their salary?", visualize=False))
#
# sql_query = model.generate_sql("Who is the highest paid person in Engineering and what is their salary?")
# print("________SQL QUERY _________")
# print(sql_query)
# print("_________OUTPUT_________")
# result = model.run_sql(sql_query)
# print(result.to_string(index=False))