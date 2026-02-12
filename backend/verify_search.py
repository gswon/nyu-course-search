import requests
import json

def test_search():
    url = "http://localhost:8000/search"
    # Search for Intro CS in Spring 2026 (1264)
    # This verifies the term parameter is passed correctly
    payload = {"query": "computer science", "limit": 5, "term": "1264"}
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            data = response.json()
            results = data.get("courses", [])
            print(f"Search returned {len(results)} results.")
            for course in results:
                print(f"- {course['id']}: {course['title']}")
                if 'sections' in course and course['sections']:
                    print(f"  Sections found: {len(course['sections'])}")
                    print(f"  Sample Section: {course['sections'][0]}")
                else:
                    print("  No sections found.")
                
            found_chem = any("CHEM-UA" in c['id'] for c in results)
            if found_chem:
                print("SUCCESS: Found Chemistry course (CHEM-UA).")
        else:
            print(f"Error: {response.status_code}")
    except Exception as e:
        print(f"Connection failed: {e}")

if __name__ == "__main__":
    test_search()
