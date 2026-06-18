import os
os.environ["AZURESEARCH_FIELDS_CONTENT_VECTOR"] = "text_vector"
os.environ["AZURESEARCH_FIELDS_CONTENT"] = "chunk"
from fastapi import  FastAPI
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from text_to_sql import train_text_to_sql
from fastapi.staticfiles import StaticFiles

load_dotenv()
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allows your Flask app to talk to FastAPI
    allow_methods=["*"], # todo restrict this
    allow_headers=["*"],
)

class ChatMessage(BaseModel):
    role: str      # "user" or "assistant"
    content: str   # The raw question text or the generated SQL query

class DataAgentQuery(BaseModel):
    user: str
    query:str
    history: Optional[List[ChatMessage]] = []

azure_env = os.getenv("USE_AZURE", False)
dummy_env = os.getenv("USE_DUMMY", True)

using_azure = str(azure_env).strip().lower() == "true"
using_dummy = str(dummy_env).strip().lower() == "true"
model = train_text_to_sql(use_azure= using_azure, use_dummy=using_dummy)

@app.post("/v0.1.0/results")
async def data_agent_api(query: DataAgentQuery):
    try:
        # Build context from chat history using a sliding window
        # Capping at the last 6 entries (3 full turns) prevents token bloat and keeps execution fast
        context_prompt = (
            "You are a precise Text-to-SQL assistant. Use the following conversation history "
            "to understand context, track pronouns (like 'them', 'their'), and maintain past filters.\n"
            "--- CONVERSATION HISTORY ---\n"
        )
        if query.history:
            recent_history = query.history[-6:]
            for message in recent_history:
                prefix = "User Question" if message.role == "user" else "Generated SQL"
                context_prompt += f"{prefix}: {message.content}\n"

        context_prompt += "--- END OF HISTORY ---\n\n"
        context_prompt += f"Current User Question: {query.query}\n"
        context_prompt += "Generate the correct SQL query matching the context and relationship history detailed above:"

        generated_sql = model.generate_sql(context_prompt)
        df_result = model.run_sql(generated_sql)
        table_data = df_result.to_dict(orient="records")
        column_headers = list(df_result.columns)
        return {
            "statusCode": 200,
            "response":generated_sql,
            "data":table_data,
            "columns": column_headers,

        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "sql": None
        }


# curl -X POST "http://127.0.0.1:8000/v0.1.0/results"      -H "Content-Type: application/json"      -d '{"user":"abc" ,  "query": "Find employees who earn more than any employee in department 2."}'
app.mount("/", StaticFiles(directory="UI", html=True), name="ui")