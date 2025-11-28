import ollama
import json

# --- MOCK DATA (The "Unstructured" Input) ---
# This simulates copying someone's "About" section from LinkedIn.
prospect_bio = """
I am a builder at heart. Spent the last 10 years scaling engineering teams from 5 to 50. 
I hate bureaucracy and slow decision-making. 
Currently obsessed with Rust and high-performance computing. 
On weekends, you can find me training for my next IronMan triathlon.
Believer in "Move Fast and Break Things."
"""

prospect_info = {
    "name": "Alex V",
    "company": "TechFlow",
    "bio": prospect_bio
}

# --- STEP 1: THE PSYCHOLOGIST AGENT ---
def analyze_bio(bio):
    print("🕵️  Analyzing prospect psychology...")
    
    system_prompt = "You are an expert behavioral psychologist. Analyze the text provided."
    
    # We ask for JSON so we can use the data programmatically
    user_prompt = f"""
    Analyze this LinkedIn Bio:
    "{bio}"
    
    Extract these 3 things in JSON format:
    1. "tone": (e.g., Casual, Formal, Intense)
    2. "obsessions": (List of technical interests)
    3. "personal_hook": (Non-work related hobby/interest)
    
    Return ONLY JSON. No other text.
    """
    
    response = ollama.chat(model='llama3', messages=[
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': user_prompt},
    ])
    
    # Llama 3 is good, but sometimes adds text. We try to parse the JSON.
    try:
        return json.loads(response['message']['content'])
    except:
        # If it fails (basic Llama quirk), we just return the raw text for now
        print("⚠️  (JSON Parse Warning) - Using raw text.")
        return response['message']['content']

# --- STEP 2: THE COPYWRITER AGENT ---
def write_personalized_email(prospect, profile):
    print("✍️  Drafting hyper-personalized email...")
    
    # Note how we feed the "profile" (psychology) into the prompt
    user_prompt = f"""
    Write a cold email to {prospect['name']} at {prospect['company']}.
    
    USE THIS PSYCHOLOGICAL PROFILE:
    - Tone to match: {profile.get('tone', 'Professional')}
    - Mention their obsession: {profile.get('obsessions', 'Tech')}
    - The "Icebreaker": Connect their "{profile.get('personal_hook', 'work')}" to our product.
    
    MY PRODUCT:
    Adya.AI (An autonomous AI agent platform). 
    USP: We are the "Rust" of AI agents—fast, safe, and built for builders.
    
    CONSTRAINT:
    - Keep it under 75 words.
    - Be punchy. No corporate fluff.
    """
    
    response = ollama.chat(model='llama3', messages=[
        {'role': 'user', 'content': user_prompt},
    ])
    
    return response['message']['content']

# --- EXECUTION ---
if __name__ == "__main__":
    print(f"--- PROCESSING BIO FOR: {prospect_info['name']} ---\n")
    
    # 1. Run Analysis
    profile = analyze_bio(prospect_info['bio'])
    print(f"🧠  PROFILE EXTRACTED: {profile}\n")
    
    # 2. Write Email
    email = write_personalized_email(prospect_info, profile)
    
    print("-" * 50)
    print(email)
    print("-" * 50)