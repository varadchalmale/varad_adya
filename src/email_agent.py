import ollama
import os

# --- CONFIGURATION ---
ADYA_USPS = {
    "safety": "Our 'Adaptive Governance Protocol' (AGP) ensures 100% compliance.",
    "speed": "Our Multi-Agentic Network deploys 10x faster than standard bots.",
    "backing": "We are backed by NVIDIA and Google."
}

# --- MOCK DATA ---
prospects = [
    {"name": "Sarah Chen", "role": "Chief Risk Officer", "company": "MedLife", "priority": "safety"},
    {"name": "Mike Ross", "role": "VP Sales", "company": "FinTech Corp", "priority": "speed"}
]

# --- THE LOGIC ---
def generate_email(prospect):
    print(f"🧠 Generating email for {prospect['name']}...")
    
    system_prompt = "You are a senior SDR at Adya.AI. Be professional and concise."
    
    user_prompt = f"""
    Write a cold email to {prospect['name']} at {prospect['company']}.
    Pitch this specific value prop: "{ADYA_USPS[prospect['priority']]}".
    Mention we are backed by "{ADYA_USPS['backing']}".
    """
    
    try:
        response = ollama.chat(model='llama3', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_prompt},
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)} (Check if Ollama is running!)"

# --- EXECUTION ---
if __name__ == "__main__":
    print("--- STARTING AGENT ---")
    
    # Ensure output directory exists
    os.makedirs("outputs", exist_ok=True)
    
    with open("outputs/email_drafts.txt", "w") as f:
        for p in prospects:
            email = generate_email(p)
            
            # Print to Screen
            print(f"\n📨 EMAIL TO: {p['name']}")
            print("-" * 40)
            print(email)
            print("-" * 40)
            
            # Save to File
            f.write(f"TO: {p['name']} ({p['company']})\n")
            f.write("-" * 40 + "\n")
            f.write(email + "\n\n")
            
    print("\n✅ DONE. Emails saved to outputs/email_drafts.txt")