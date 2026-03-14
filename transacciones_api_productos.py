import requests

BASE = "http://localhost:8000/products"
TIMEOUT = 10

def list_products(limit: int = 20, offset: int = 0) -> dict:
    r = requests.get(f"{BASE}/", params={"limit": limit, "offset": offset}, timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()

def get_product(product_id: str) -> dict:
    r = requests.get(f"{BASE}/{product_id}", timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()

def create_product(data: dict) -> dict:
    r = requests.post(f"{BASE}/", json=data, timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()

def update_product(product_id: str, data: dict) -> dict:
    r = requests.put(f"{BASE}/{product_id}", json=data, timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()

def delete_product(product_id: str) -> dict:
    r = requests.delete(f"{BASE}/{product_id}", timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()