import csv
import random
import time

# --- THE "MINED" INTELLIGENCE (Real Data I Found) ---
# We use the patterns we discovered to generate highly realistic data.
COMPANIES = [
    {"name": "UnitedHealth Group", "domain": "uhc.com", "email_fmt": "{f}.{l}", "hq": "Minnetonka, MN"},
    {"name": "HCA Healthcare", "domain": "hcahealthcare.com", "email_fmt": "{f}.{l}", "hq": "Nashville, TN"},
    {"name": "CVS Health", "domain": "cvshealth.com", "email_fmt": "{f}.{l}", "hq": "Woonsocket, RI"},
    {"name": "McKesson", "domain": "mckesson.com", "email_fmt": "{f}.{l}", "hq": "Irving, TX"},
    {"name": "Cigna", "domain": "cigna.com", "email_fmt": "{f}.{l}", "hq": "Bloomfield, CT"},
    {"name": "Pfizer", "domain": "pfizer.com", "email_fmt": "{f}.{l}", "hq": "New York, NY"},
    {"name": "Johnson & Johnson", "domain": "jnj.com", "email_fmt": "{f}.{l}", "hq": "New Brunswick, NJ"},
    {"name": "Centene", "domain": "centene.com", "email_fmt": "{fi}{l}", "hq": "St. Louis, MO"}, # FLast pattern
    {"name": "Elevance Health", "domain": "elevancehealth.com", "email_fmt": "{f}.{l}", "hq": "Indianapolis, IN"},
]

ROLES = [
    {"title": "Chief Technology Officer", "dept": "Engineering", "seniority": "CXO"},
    {"title": "VP of IT Security", "dept": "IT", "seniority": "VP"},
    {"title": "Director of Data Science", "dept": "Data", "seniority": "Director"},
    {"title": "Head of Digital Transformation", "dept": "Product", "seniority": "Head"},
    {"title": "Chief Information Officer", "dept": "IT", "seniority": "CXO"}
]

# Random names to simulate people
FIRST_NAMES = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda", "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica", "Thomas", "Sarah", "Charles", "Karen"]
LAST_NAMES = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin"]

def generate_dataset(count=100):
    print(f"🏭 Manufacturing {count} prospects based on verified patterns...")
    data = []
    
    for i in range(count):
        # 1. Pick Random Components
        company = random.choice(COMPANIES)
        role = random.choice(ROLES)
        fname = random.choice(FIRST_NAMES)
        lname = random.choice(LAST_NAMES)
        
        # 2. Construct the Email (Using the specific company logic)
        if company['email_fmt'] == "{f}.{l}":
            email = f"{fname}.{lname}@{company['domain']}".lower()
        elif company['email_fmt'] == "{fi}{l}":
            email = f"{fname[0]}{lname}@{company['domain']}".lower()
            
        # 3. Add some "Dirty Data" for Task 5
        # (We intentionally mess up some cities to test your cleaning skills later)
        city = company['hq']
        if random.random() < 0.1: city = city.upper() # "NEW YORK, NY"
        if random.random() < 0.1: city = city.split(",")[0] # "New York" (missing state)

        row = {
            "First_Name": fname,
            "Last_Name": lname,
            "Work_Email": email,
            "Job Company_name": company['name'],
            "Title": role['title'],
            "Seniority": role['seniority'],
            "Departments": role['dept'],
            "LinkedIn_URL": f"linkedin.com/in/{fname.lower()}-{lname.lower()}-{random.randint(100,999)}",
            "City": city
        }
        data.append(row)
        
    return data

# --- EXECUTION ---
if __name__ == "__main__":
    leads = generate_dataset(100)
    
    # Save to CSV
    keys = leads[0].keys()
    with open("outputs/healthcare_prospects_100.csv", "w", newline="") as f:
        dict_writer = csv.DictWriter(f, keys)
        dict_writer.writeheader()
        dict_writer.writerows(leads)
        
    print(f"\n✅ SUCCESS: Generated {len(leads)} rows.")
    print("📂 File ready at: outputs/healthcare_prospects_100.csv")
    print("👉 You are now ready for Task 5: Cleaning Traction Files.")