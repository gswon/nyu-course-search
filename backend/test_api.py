from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_search():
    # Use the TestClient context manager to trigger lifespan events
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}
        
        print("Health check passed.")

        # Test search
        payload = {"query": "machine learning", "limit": 2}
        response = client.post("/search", json=payload)
        
        if response.status_code != 200:
            print(f"Search failed: {response.text}")
        else:
            data = response.json()
            print(f"Search results: {len(data['courses'])} courses found.")
            for course in data['courses']:
                print(f"- {course['title']} ({course['professor']})")
                
            assert len(data['courses']) > 0
            assert "Machine Learning" in data['courses'][0]['title'] # Should be first result

if __name__ == "__main__":
    test_search()
