from fastapi import FastAPI
from typing import Any
from scalar_fastapi import get_scalar_api_reference

app = FastAPI()

# simple dictionary
db = {
    12701: {
        "weight": .6,
        "content": "glassware",
        "status": "placed"
    },
    12702: {
            "weight": 2.3,
            "content": "books",
            "status": "shiped"
    },
    12703: {
            "weight": 1.1,
            "content": "electronics",
            "status": "delivered"
    },
    12704: {
            "weight": 3.5,
            "content": "furniture",
            "status": "in transit"
    },
    12705: {
            "weight": .9,
            "content": "clothing",
            "status": "returned"
    }

}

@app.get("/shipment/latest")
def get_latest_shipment():
    return {
        "id": 12798,
        "weight": .6,
        "content": "glassware",
        "status": "placed"
    }

@app.get("/shipment/{id}")
def get_shipment(id: int) -> dict[str, Any]:
    return {
        "id": id,
        "weight": 1.2,
        "content": "Wooden table",
        "status": "in transit"
    }

# Scalara API Doc
@app.get("/scalar", include_in_schema=False)
def get_scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar API"
    )