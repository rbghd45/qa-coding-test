import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
data = response.json()

assert response.status_code == 200, f"Expected 200, got {response.status_code}"
assert data["id"] == 1
assert "title" in data

print("✅ API 테스트 통과")