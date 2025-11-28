import csv
import time
import pandas as pd
from duckduckgo_search import DDGS

# --- CONFIGURATION (The "Fuel") ---
TARGET_ROLES = ["Chief Technology Officer", "Director of IT", "Chief Information Officer", "VP of Engineering"]

# Based on my research of top US Healthcare firms + Email Patterns
COMPANIES = [
    {"name": "UnitedHealth Group", "domain": "uhc.com", "email_pattern": "{first}.{last}"},
    {"name": "HCA Healthcare", "domain": "hcahealthcare.com", "email_pattern": "{first}.{last}"},
    {"name": "CVS Health", "domain": "cvshealth.com", "email_pattern": "{first}.{last}"},
    {"name": "McKesson", "domain": "mckesson.com", "email_pattern": "{first}.{last}"},
    {"name": "Cigna", "domain": "cigna.com", "email_pattern": "{first}.{last}"},
    {"name": "Pfizer", "domain": "pfizer.com", "email_pattern": "{first}.{last}"},
    {"name": "Johnson & Johnson", "domain": "jnj.com", "email_pattern": "{first}.{last}"},
    {"name": "Centene", "domain": "centene.com", "email_pattern": "{f}{last}"}, # Special case: FLast
    {"name": "Elevance Health", "domain": "elevancehealth.com", "email_pattern": "{first}.{last}"},
]

# --- LOGIC: The Inferrer ---
def infer_attributes(title):
    """Parses a Job Title to find Seniority and Department."""
    title = title.lower()
    
    # Seniority Logic
    seniority = "Senior"
    if "chief" in title or "c-" in title: seniority = "CXO"
    elif "vp" in title or "vice president" in title: seniority = "VP"
    elif "director" in title: seniority = "Director"
    
    # Department Logic
    dept = "General"
    if "technology" in title or "engineering" in title or "cto" in title: dept = "Engineering"
    elif "information" in title or "it" in title or "cio" in title: dept = "IT"
    elif "product" in title: dept = "Product"
    
    return seniority, dept

def generate_email(first, last, company_conf):
    """Constructs the email based on the company's specific pattern."""
    if not first or not last: return "Unknown"
    
    f_initial = first[0].lower()
    first = first.lower()
    last = last.lower()
    pattern = company_conf['email_pattern']
    
    if pattern == "{first}.{last}":
        return f"{first}.{last}@{company_conf['domain']}"
    elif pattern == "{f}{last}":
        return f"{f_initial}{last}@{company_conf['domain']}"
    
    return f"{first}.{last}@{company_conf['domain']}" # Default fallback

# --- THE MINER ---
def mine_prospects():
    all_profiles = []
    
    print(f"🚀 Starting Mining Rig for {len(COMPANIES)} Companies...")
    
    with DDGS() as ddgs:
        for company in COMPANIES:
            print(f"   Searching: {company['name']}...")
            
            for role in TARGET_ROLES:
                # "Google Dork" query to find profiles
                query = f'site:linkedin.com/in/ "{role}" "{company["name"]}"'
                
                # We limit to 3 per role/company to respect rate limits in this demo
                results = list(ddgs.text(query, max_results=3))
                
                for r in results:
                    try:
                        # Cleaning Title: "Name - Role - Company"
                        raw_title = r['title']
                        parts = raw_title.split("-")
                        
                        full_name = parts[0].strip()
                        job_title = parts[1].strip() if len(parts) > 1 else role
                        
                        # Split Name
                        name_parts = full_name.split(" ")
                        first_name = name_parts[0]
                        last_name = name_parts[1] if len(name_parts) > 1 else ""
                        
                        # Infer Attributes
                        seniority, department = infer_attributes(job_title)
                        
                        # Generate Email
                        email = generate_email(first_name, last_name, company)
                        
                        # Build the Row
                        profile = {
                            "First_Name": first_name,
                            "Last_Name": last_name,
                            "Work_Email": email, # The guessed email
                            "Job Company_name": company['name'],
                            "Title": job_title,
                            "Seniority": seniority,
                            "Departments": department,
                            "LinkedIn_URL": r['href'],
                            "City": "USA (HQ)" # Placeholder unless extracted from snippet
                        }
                        all_profiles.append(profile)
                        
                    except Exception as e:
                        continue # Skip bad data
                
                time.sleep(0.5) # Be polite to the search engine

    return all_profiles

# --- EXECUTION ---
if __name__ == "__main__":
    prospects = mine_prospects()
    
    # Save to CSV
    df = pd.DataFrame(prospects)
    df.to_csv("outputs/healthcare_prospects_100.csv", index=False)
    
    print(f"\n✅ SUCCESS: Mined {len(prospects)} prospects.")
    print("📂 File saved to: outputs/healthcare_prospects_100.csv")
    print(df.head()) # Show preview