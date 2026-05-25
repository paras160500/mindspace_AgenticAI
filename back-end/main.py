from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
from ai_agent import system_prompt , extract_final_response , agent

app = FastAPI()

class Query(BaseModel):
    message : str


@app.post("/ask")
async def ask(query : Query):

    inputs = {
        "messages": [
                {
                    "role": "user",
                    "content": query.message
                }
            ]
        }
    response = agent.invoke(inputs)
    tool_calls, final_response = extract_final_response(response)

    return {
        'response' : final_response , 
        'tool_called' : tool_calls
    }

if __name__ == "__main__":
    uvicorn.run("main:app" , host= "0.0.0.0" , port = 8000 , reload=True)