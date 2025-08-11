import asyncio, json, httpx

async def run():
    wsid = "ESTATE_CLIENT_001"
    payload = {
      "family_structure": {
        "spouse":"Linda Johnson",
        "children":["David Johnson (35)","Emily Carter (32)"],
        "grandchildren":["Noah (8)","Ava (5)","Liam (2)"]
      },
      "estate_goals":["minimize_estate_tax","provide_education_funding","charitable_giving"],
      "current_documents":["will_2020.pdf","trust_agreement.pdf"],
      "total_estate_value":"$4.2M"
    }
    async with httpx.AsyncClient(base_url="http://127.0.0.1:8000") as client:
        r = await client.post(f"/process/{wsid}", json=payload)
        print(json.dumps(r.json(), indent=2))

if __name__ == "__main__":
    asyncio.run(run())
