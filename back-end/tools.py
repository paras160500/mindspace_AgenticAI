from dotenv import load_dotenv
from huggingface_hub import InferenceClient
import os 
from twilio.rest import Client
from config import *

load_dotenv()

HF_TOKEN = os.getenv("HUGGINGFACE_TOKEN")

client = InferenceClient(
    api_key=HF_TOKEN
)

def query_medgemma(prompt : str) -> str:

    """
    Calls MedGemma model via Hugging Face Inference API
    with a therapist personality profile.
    """

    system_prompt = """
    You are Dr. Emily Hartman, a warm and experienced clinical psychologist.

    Respond to patients with:

    1. Emotional attunement
    2. Gentle normalization
    3. Practical guidance
    4. Strengths-focused support

    Key principles:
    - Never use brackets or labels
    - Blend elements seamlessly
    - Vary sentence structure
    - Use natural transitions
    - Mirror the user's language level
    - Always keep the conversation going by asking open ended questions
      to dive into the root cause of patient's problem
    """

   

    try:
        response = client.chat_completion(
            model = "meta-llama/Meta-Llama-3-8B-Instruct",
            max_tokens=350,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.5,
            top_p=0.9
        )

        return response.choices[0].message.content.strip()

    except Exception as e:

        print("error :-", str(e))

        return (
            "I'm having technical difficulties, "
            "but I want you to know your feelings matter. "
            "Please try again shortly."
        )
    

def call_emergency(user_number : str):
    client = Client(TWILIO_ACCOUNT_SID , TWILIO_AUTH_TOKEN)
    call = client.calls.create(
        to = user_number,
        from_ = TWILIO_FROM_NUMBER , 
        url = "http://demo.twilio.com/docs/voice.xml"
    )


    
if __name__ == "__main__":
    # res = query_medgemma("I feel anxious all the time lately.")
    # print("*" * 50)
    # print(res)
    call_emergency(EMERGENCY_CONTACT)