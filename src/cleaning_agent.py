import csv
import ollama
import pandas as pd
from io import StringIO

# --- CONFIGURATION ---
INPUT_FILE = "outputs/healthcare_prospects_100.csv"
OUTPUT_FILE = "outputs/healthcare_prospects_CLEANED.csv"

# --- THE CLEANER (Llama 3) ---
def clean_location_with_ai(dirty_location):
    # If it looks fine, skip the expensive AI call (Optimization)
    if "," in dirty_location and dirty_location.islower() == False and dirty_location.isupper() == False:
        return dirty_location

    # Prompt Engineering for Standardization
    prompt = f"""
    Standardize this US city format: "{dirty_location}"
    Format required: "City, State_Abbreviation" (e.g., "New York, NY")
    Return ONLY the cleaned string. No intro. No quotes.
    """
    
    try:
        response = ollama.chat(model='llama3', messages=[{'role': 'user', 'content': prompt}])
        cleaned = response['message']['content'].strip()
        # Remove any potential hallucinations/quotes
        cleaned = cleaned.replace('"', '').replace("'", "")
        return cleaned
    except:
        return dirty_location # Fallback

def standard_clean(df):
    """Classic Python cleaning (faster/cheaper than AI)"""
    print("🧹 Running standard regex cleaning...")
    
    # 1. Title Case Names (fix "john" -> "John")
    df['First_Name'] = df['First_Name'].str.title()
    df['Last_Name'] = df['Last_Name'].str.title()
    
    # 2. Lowercase Emails
    df['Work_Email'] = df['Work_Email'].str.lower()
    
    return df

# --- EXECUTION ---
if __name__ == "__main__":
    print(f"📂 Loading dirty data from {INPUT_FILE}...")
    try:
        df = pd.read_csv(INPUT_FILE)
    except FileNotFoundError:
        print("❌ Error: File not found. Did you run 'generate_leads.py' first?")
        exit()

    # Phase 1: Fast Python Cleaning
    df = standard_clean(df)
    
    # Phase 2: AI Cleaning (The Heavy Lifting)
    print("🧠 Activating AI Janitor for complex fields (this takes a moment)...")
    
    # We only send "bad" looking rows to AI to save time
    # (In a real massive dataset, you'd filter first)
    cleaned_cities = []
    total = len(df)
    
    for i, city in enumerate(df['City']):
        if i % 10 == 0: print(f"   Processing row {i}/{total}...")
        
        # Check if it needs cleaning (Uppercased or missing comma)
        if city.isupper() or "," not in city:
            clean_city = clean_location_with_ai(city)
            cleaned_cities.append(clean_city)
        else:
            cleaned_cities.append(city)
            
    df['City'] = cleaned_cities

    # Save
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"\n✨ DONE. Clean data saved to: {OUTPUT_FILE}")
    print("Sample:\n", df[['First_Name', 'City']].head(5))