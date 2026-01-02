import requests
import json
from datetime import datetime
import uuid

# --- CONFIGURATION ---
# These URLs simulate external enterprise systems (like Salesforce or Workday)
SOURCE_A_URL = "https://jsonplaceholder.typicode.com/users" # Simulates a CRM
SOURCE_B_URL = "https://randomuser.me/api/?results=5"       # Simulates an HR System

def fetch_data(url):
    """
    Connects to an external API and fetches raw data.
    This mimics the 'API Connector' role.
    """
    try:
        response = requests.get(url)
        response.raise_for_status() # Check for HTTP errors
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from {url}: {e}")
        return None

def normalize_user_data(raw_data, source_type):
    """
    The 'Normalization Layer'.
    Takes data from different sources and converts it into ONE standard format.
    """
    normalized_list = []

    # LOGIC FOR SOURCE A (JSONPlaceholder)
    if source_type == "CRM_System":
        for user in raw_data:
            # Mapping fields to our Unified Schema
            normalized_user = {
                "id": str(user['id']),
                "full_name": user['name'],
                "email": user['email'].lower(),
                "city": user['address']['city'],
                "source_system": "CRM_System_A",
                "synced_at": datetime.now().isoformat()
            }
            normalized_list.append(normalized_user)

    # LOGIC FOR SOURCE B (RandomUser)
    elif source_type == "HR_System":
        # RandomUser API wraps data in a 'results' key
        users = raw_data.get('results', [])
        for user in users:
            # Mapping fields (Notice the structure is different here)
            normalized_user = {
                "id": str(uuid.uuid4()), # Generate ID as this API doesn't provide a simple one
                "full_name": f"{user['name']['first']} {user['name']['last']}",
                "email": user['email'].lower(),
                "city": user['location']['city'],
                "source_system": "HR_System_B",
                "synced_at": datetime.now().isoformat()
            }
            normalized_list.append(normalized_user)

    return normalized_list

def main():
    print("Starting Identity Data Sync...")

    # 1. Fetch from Source A
    print("Fetching from CRM System...")
    data_a = fetch_data(SOURCE_A_URL)
    norm_a = normalize_user_data(data_a, "CRM_System")

    # 2. Fetch from Source B
    print("Fetching from HR System...")
    data_b = fetch_data(SOURCE_B_URL)
    norm_b = normalize_user_data(data_b, "HR_System")

    # 3. Merge Data
    # This is the 'Unified Data' requested in the job description
    all_users = norm_a + norm_b

    # 4. Save to JSON (Simulating saving to a Database)
    with open("unified_identity_data.json", "w") as f:
        json.dump(all_users, f, indent=4)

    print(f"Successfully synced {len(all_users)} users into 'unified_identity_data.json'")

if __name__ == "__main__":
    main()