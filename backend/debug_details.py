import requests
import json

DETAILS_URL = "https://bulletins.nyu.edu/class-search/api/?page=fose&route=details"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Content-Type": "application/json",
    "Referer": "https://bulletins.nyu.edu/class-search/"
}

def debug_details():
    # Payload mimic from browser agent step 417
    # {
    #   "group": "code:CS-UH 1001",
    #   "key": "",
    #   "srcdb": "1264",
    #   "matched": "crn:16754,16755"
    # }
    
    # Let's try to mimic that structure exactly for a known course
    # I'll first run a search to get the CRNs for "Introduction to Computer Science"
    # Then construct this payload.
    
    SEARCH_URL = "https://bulletins.nyu.edu/class-search/api/?page=fose&route=search"
    term = "1264" # Spring 2026
    
    search_payload = {
        "other": {"srcdb": term},
        "criteria": [
            {"field": "abc", "value": "a"},
            {"field": "keyword", "value": "CSCI-UA 101"} # Using specific code for test
        ]
    }
    
    print("Searching to get CRNs...")
    res = requests.post(SEARCH_URL, headers=HEADERS, json=search_payload)
    if res.status_code != 200:
        print("Search failed")
        return

    data = res.json()
    if not data.get("results"):
        print("No results found")
        return

    print(f"Total Results: {len(data['results'])}")
    
    # Filter for CAS Intro CS
    target_code = "CSCI-UA 101"
    matching_sections = [r for r in data['results'] if r.get('code') == target_code]
    print(f"Found {len(matching_sections)} sections for {target_code}")
    
    if not matching_sections:
        print("No sections found for CSCI-UA 101, dumping all codes:")
        print([r.get('code') for r in data['results']][:10])
        return

    for i, section in enumerate(matching_sections):
        print(f"\nSection {i+1}:")
        print(f"  CRN: {section.get('crn')}")
        print(f"  Type: {section.get('schd')} {section.get('no')}")
        print(f"  Instructor: {section.get('instr')}") 
        print(f"  Meets: {section.get('meets')}")
    
    # Now try to get details for the FIRST section with empty key
    first_result = matching_sections[0]
    
    # Construct details payload with empty key
    payload_1 = {
        "group": f"code:{first_result['code']}",
        "key": "", 
        "srcdb": term,
        "matched": f"crn:{first_result['crn']}"
    }
    
    print("\nAttempt 1 (Empty Key):", payload_1)
    d_res = requests.post(DETAILS_URL, headers=HEADERS, json=payload_1)
    print("Status:", d_res.status_code)
    try:
        details_json = d_res.json()
        print("Response 1 Keys:", list(details_json.keys()))
        print("Vary Fields:", details_json.get('varyFields'))
        print("All In Group:", details_json.get('allInGroup'))
        print("All Sections HTML:", details_json.get('all_sections'))
    except:
        pass

    # Strategy 2: key from search
    payload_2 = {
        "group": f"code:{first_result['code']}",
        "key": first_result['key'], 
        "srcdb": term,
        "matched": f"crn:{first_result['crn']}"
    }
    print("\nAttempt 2 (Key from search):", payload_2)
    d_res = requests.post(DETAILS_URL, headers=HEADERS, json=payload_2)
    print("Status:", d_res.status_code)
    try:
        details = d_res.json()
        print("Success! Details keys:", list(details.keys()))
        # Check for sections/instructors
        # Usually it returns HTML or a structured object
        print("Response 2 (sample):", str(details)[:1000])
    except:
        print("Response 2 Text:", d_res.text[:500])

if __name__ == "__main__":
    debug_details()
