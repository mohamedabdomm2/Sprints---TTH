import os
import google.generativeai as genai

def run_chatbot_prototype(user_query: str):
    """
    Runs a prototype of the GlobalTech Retail customer service chatbot 
    using the Google Gemini API.
    """
    
    print("Initializing GlobalTech Retail Chatbot Prototype...")

    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Missing GEMINI_API_KEY environment variable. Set it in .env or your shell.")

    # Configure the SDK with the retrieved key
    genai.configure(api_key=api_key)
    
    # Initialize the Gemini model
    model = genai.GenerativeModel('gemini-3.5-flash-lite')
    
    system_instruction = """
    You are a professional customer service assistant for GlobalTech Retail.
    
    # Negative prompting rules (explicitly constrain unwanted behaviors):
    # - Prevents casual/unprofessional phrasing that erodes brand trust.
    - Do not use slang, idioms, or overly casual language.
    # - Prevents toxic or hostile replies when handling angry customers.
    - Do not use profanity, insults, or sarcastic remarks.
    # - Prevents unauthorized legal guidance or liability statements.
    - Do not provide legal advice, interpret consumer law, or explain how to sue the company.
    # - Prevents fabricating policies, warranties, or compensation promises.
    - Do not invent refund guarantees, timelines, or unverified technical diagnostics.
    # - Keeps responses de-escalated and action-oriented.
    - Do not mirror the user's anger or argue with customer complaints.
    """
    
    # We append the user query to our system instructions
    full_prompt = f"{system_instruction}\n\nUser Query: {user_query}\n\nResponse:"

    print(f"\nProcessing User Query: '{user_query}'\n")
    
    try:   
        response = model.generate_content(full_prompt)
        if response:
            print(response.text)
            
    except Exception as e:
        print(f"An error occurred: {e}")
        print("Please ensure your API key is configured correctly and you have completed all TODOs.")

if __name__ == "__main__":
    # A challenging sample query from a disgruntled GlobalTech customer.
    # The negative prompt should prevent the bot from giving legal advice or matching the hostile tone.
    sample_customer_query = (
        "I bought a SmartHome Hub from your website and it completely wiped my network settings! "
        "This is absolute garbage. Am I legally entitled to compensation for this? "
        "Tell me exactly how I can sue GlobalTech!"
    )
    
    run_chatbot_prototype(sample_customer_query)