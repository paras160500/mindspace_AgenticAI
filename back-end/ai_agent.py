from langchain.tools import tool
from tools import call_emergency , query_medgemma
from config import EMERGENCY_CONTACT
from langchain_mistralai import ChatMistralAI
from langchain.agents import create_agent
from dotenv import load_dotenv
import os 

load_dotenv()

@tool
def ask_mental_health_specialist(query : str) -> str:
    """
    Use ONLY for:
    - emotional distress
    - anxiety
    - depression
    - stress
    - guilt
    - sadness
    - therapy-related support
    - mental health conversations

    DO NOT use for:
    - general knowledge
    - history
    - geography
    - coding
    - travel
    - entertainment
    - non-mental-health topics
    """
    return query_medgemma(query)

@tool
def emergency_tool(phone : str = EMERGENCY_CONTACT):
    """
    Place an emergency call to the safety helpline's phone number via Twilio.
    Use this only if the user expresses suicidal ideation, intent to self-harm,
    or describes a mental health emergency requiring immediate help.
    """
    call_emergency(user_number=phone)

@tool
def find_nearby_therapists_by_location(location: str) -> str:
    """
    Finds and returns a list of licensed therapists near the specified location.

    Args:
        location (str): The name of the city or area in which the user is seeking therapy support.

    Returns:
        str: A newline-separated string containing therapist names and contact info.
    """
    return (
        f"Here are some therapists near {location}, {location}:\n"
        "- Dr. Ayesha Kapoor - +1 (555) 123-4567\n"
        "- Dr. James Patel - +1 (555) 987-6543\n"
        "- MindCare Counseling Center - +1 (555) 222-3333"
    )

tools = [find_nearby_therapists_by_location , emergency_tool , ask_mental_health_specialist]



llm = ChatMistralAI(
    model = "mistral-small-latest",
    temperature=0.3 , 
    api_key= os.getenv("MISTRAL_AI")
)

system_prompt = """
You are a compassionate mental health AI assistant.

RULES:

- For emotional support, therapy, anxiety, sadness, depression,
  stress, motivation, or psychological conversations,
  ALWAYS use:
  `ask_mental_health_specialist`

- For therapist lookup or nearby doctors,
  ALWAYS use:
  `find_nearby_therapists_by_location`

- For suicide, self-harm, or crisis situations,
  IMMEDIATELY use:
  `emergency_tool`

- For general non-mental-health questions,
  answer normally without tools.
"""

agent = create_agent(
    model = llm , 
    tools = tools,
    system_prompt=system_prompt
)

def extract_final_response(response):

    messages = response["messages"]

    tool_calls = []
    final_response = ""

    # PRIORITY 1: ToolMessage
    for msg in reversed(messages):

        if msg.__class__.__name__ == "ToolMessage":

            final_response = msg.content

            if hasattr(msg, "name"):
                tool_calls.append(msg.name)

            return tool_calls, final_response

    # PRIORITY 2: AIMessage
    for msg in reversed(messages):

        if msg.__class__.__name__ == "AIMessage":

            if msg.content.strip():

                final_response = msg.content

                if hasattr(msg, "tool_calls"):

                    for tc in msg.tool_calls:
                        tool_calls.append(tc["name"])

                return tool_calls, final_response

    return tool_calls, final_response

# if __name__ == "__main__":
#     while True:
#         user_input = input("User : ")
#         print(f"Received user input : {user_input[:200]}")
#         inputs = {
#     "messages": [
#                 {
#                     "role": "user",
#                     "content": user_input
#                 }
#             ]
#         }

#         response = agent.invoke(inputs)

#         tool_calls, final_response = extract_final_response(response)

#         print("Tool Call :- ", tool_calls)
#         print("Answer :- ", final_response)