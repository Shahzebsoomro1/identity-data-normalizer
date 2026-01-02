# Multi-Source Identity Data Normalizer

## Project Overview
This project is a middleware component designed to integrate disjointed enterprise systems. It simulates fetching identity data from multiple external REST APIs (representing a CRM and an HR system), normalizes the data into a unified JSON schema, and prepares it for synchronization.

## Features
- **API Integration:** Connects to multiple RESTful endpoints (`JSONPlaceholder` and `RandomUser.me`).
- **Data Normalization:** Maps inconsistent field names (e.g., `address.city` vs `location.city`) into a standardized schema.
- **Unified ID Generation:** Generates UUIDs for records lacking consistent primary keys.
- **Mock Enterprise Architecture:** Simulates the logic required for Salesforce/Workday connectors.

## Technology Stack
- **Language:** Python 3.x
- **Libraries:** `requests`, `json`, `uuid`
- **Architecture:** ETL (Extract, Transform, Load) logic

## How to Run
1. Clone the repository.
2. Install dependencies: `pip install requests`
3. Run the script: `python data_sync.py`
4. Output is saved to `unified_identity_data.json`