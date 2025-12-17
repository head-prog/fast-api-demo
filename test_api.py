import requests
import json

BASE_URL = "http://127.0.0.1:8000"

print("=" * 60)
print("TESTING FASTAPI ENDPOINTS")
print("=" * 60)

# Test 1: GET /
print("\n1. Testing GET / (Root)")
response = requests.get(f"{BASE_URL}/")
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")

# Test 2: GET /products (List all)
print("\n2. Testing GET /products (List all products)")
response = requests.get(f"{BASE_URL}/products")
print(f"Status: {response.status_code}")
products = response.json()
print(f"Response: {json.dumps(products, indent=2)}")

# Test 3: GET /products/{id} (Get single product)
print("\n3. Testing GET /products/1 (Get product by ID)")
response = requests.get(f"{BASE_URL}/products/1")
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")

# Test 4: GET /products/{id} (Non-existent product)
print("\n4. Testing GET /products/999 (Non-existent product)")
response = requests.get(f"{BASE_URL}/products/999")
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")

# Test 5: POST /products (Create new product)
print("\n5. Testing POST /products (Create new product)")
new_product = {
    "name": "Product 4",
    "description": "New test product",
    "price": 40.0,
    "quantity": 400
}
response = requests.post(f"{BASE_URL}/products", json=new_product)
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")
created_id = response.json()["product"]["id"]

# Test 6: PUT /product/{id} (Update product)
print(f"\n6. Testing PUT /product/1 (Update product)")
updated_product = {
    "name": "Product 1 Updated",
    "description": "Updated description",
    "price": 15.0,
    "quantity": 150
}
response = requests.put(f"{BASE_URL}/product/1", json=updated_product)
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")

# Test 7: Verify the update
print("\n7. Verifying update - GET /products/1")
response = requests.get(f"{BASE_URL}/products/1")
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")

# Test 8: POST another product
print("\n8. Testing POST /products (Create second new product)")
new_product2 = {
    "name": "Product 5",
    "description": "Another test product",
    "price": 50.0,
    "quantity": 500
}
response = requests.post(f"{BASE_URL}/products", json=new_product2)
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")

# Test 9: List all products after additions
print("\n9. Testing GET /products (List all after additions)")
response = requests.get(f"{BASE_URL}/products")
print(f"Status: {response.status_code}")
products = response.json()
print(f"Total products: {len(products)}")
for p in products:
    print(f"  - ID: {p['id']}, Name: {p['name']}, Price: {p['price']}")

# Test 10: DELETE /product/{id} (Delete product)
print(f"\n10. Testing DELETE /product/2 (Delete product)")
response = requests.delete(f"{BASE_URL}/product/2")
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")

# Test 11: Verify deletion
print("\n11. Verifying deletion - GET /products/2")
response = requests.get(f"{BASE_URL}/products/2")
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")

# Test 12: List all products after deletion
print("\n12. Testing GET /products (List all after deletion)")
response = requests.get(f"{BASE_URL}/products")
print(f"Status: {response.status_code}")
products = response.json()
print(f"Total products: {len(products)}")
for p in products:
    print(f"  - ID: {p['id']}, Name: {p['name']}, Price: {p['price']}")

# Test 13: DELETE non-existent product
print("\n13. Testing DELETE /product/999 (Non-existent product)")
response = requests.delete(f"{BASE_URL}/product/999")
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")

# Test 14: UPDATE non-existent product
print("\n14. Testing PUT /product/999 (Non-existent product)")
response = requests.put(f"{BASE_URL}/product/999", json=updated_product)
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")

print("\n" + "=" * 60)
print("ALL TESTS COMPLETED")
print("=" * 60)
