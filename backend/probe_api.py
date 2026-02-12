import requests
import json

URL = "https://bulletins.nyu.edu/class-search/api/?page=fose&route=search"

def extract_schedule():
    print(f"Probing {URL}...")
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36",
        "Content-Type": "application/json"
    }
    
    # payload guess based on CourseLeaf patterns
    payload = {
        "other": {"srcdb": "1254"}, # Spring 2025
        "criteria": [
            {"field": "keyword", "value": "Computer Science"}
        ]
    }
    
    try:
        # Try POST Search
        print("Attempting Search POST...")
        response = requests.post(URL, headers=headers, json=payload)
        
        if response.status_code == 200:
            data = response.json()
            if "results" in data:
                print(f"Found {len(data['results'])} results.")
                
                # Find a course that looks like it should have a schedule
                target_course = None
                for c in data['results']:
                    if "Intro" in c['title']:
                        target_course = c
                        break
                
                if not target_course:
                    target_course = data['results'][0]
                    
                print("Target Course:", target_course['code'], target_course['title'])
                print("Search Result Data:", json.dumps(target_course, indent=2))
                
                # Now correct DETAILS endpoint
                DETAILS_URL = "https://bulletins.nyu.edu/class-search/api/?page=fose&route=details"
                
                # Payload construction based on CourseLeaf patterns
                # key is usually the main ID.
                # sometimes it needs 'srcdb' and 'key'
                details_payload = {
                    "group": f"code:{target_course['code']}",
                    "key": target_course['key'],
                    "srcdb": "1254",
                    "matched": f"crn:{target_course['crn']}"
                }
                
                print(f"Probing DETAILS {DETAILS_URL} with payload {details_payload}...")
                det_response = requests.post(DETAILS_URL, headers=headers, json=details_payload)
                print(f"Details Status: {det_response.status_code}")
                print("Details Response:", det_response.text[:2000]) # Print more to see structure
                
            else:
                print("Response JSON:", str(data)[:500])
        else:
             print(f"Search Failed: {response.status_code}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    extract_schedule()
