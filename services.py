import os
import dotenv
import httpx

dotenv.load_dotenv()

API_KEY = os.getenv("APIKEY")
STORE = os.getenv("STORE")

BASE_URL = f"https://{STORE}/admin/api/2025-07/"
HEADERS = {"X-Shopify-Access-Token": API_KEY}


async def get_customers():
    url = f"{BASE_URL}customers.json"

    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=HEADERS)

    customers = response.json().get("customers", [])
    if not customers:
        return {"message": "No customers found yet"}

    simple_customers = [
        {
            "id": c["id"],
            "name": c["first_name"],
            "email": c["email"],
        }
        for c in customers
    ]

    return {"message": "Customers fetched successfully", "customers": simple_customers}
