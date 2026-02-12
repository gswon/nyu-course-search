import requests
import json

API_URL = "https://bulletins.nyu.edu/class-search/api/?page=fose&route=search"
DETAILS_URL = "https://bulletins.nyu.edu/class-search/api/?page=fose&route=details"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Content-Type": "application/json",
    "Referer": "https://bulletins.nyu.edu/class-search/"
}

class AlbertService:
    def fetch_schedule(self, course_id: str, term: str = "1264"):
        """
        Fetches real-time schedule and instructor for a given course ID and term.
        Srcdb: 1254 (Spring 2025), 1264 (Spring 2026), etc.
        """
        # Search Payload
        payload = {
            "other": {"srcdb": term},
            "criteria": [
                {"field": "abc", "value": "a"}, # Required generic field often sent by UI
                {"field": "keyword", "value": course_id} # Search by course code
            ]
        }
        
        try:
            # 1. Search to get the Key and CRN
            response = requests.post(API_URL, headers=HEADERS, json=payload, timeout=3)
            if response.status_code != 200:
                print(f"Albert Search Failed: {response.status_code}")
                return None
                
            data = response.json()
            if "results" not in data or not data["results"]:
                return None
            
            # Parse all matching sections
            sections = []
            
            # Filter results for exact course code match to handle fuzzy search
            matching_results = [res for res in data["results"] if res.get("code") == course_id]
            
            if not matching_results:
                # Fallback: if no exact match, use the first result if it's close
                # But for sections logic, we probably want exact matches to aggregate them
                if data["results"]:
                     matching_results = [data["results"][0]]
            
            schedule_summary = []
            instructor_summary = "Staff" # Default

            for res in matching_results:
                # Extract section details
                section_no = res.get("no", "")
                section_type = res.get("schd", "") # LEC, REC, LAB
                meetings = res.get("meets", "")
                instructor = res.get("instr", "")
                status = res.get("stat", "") # A, C, W
                crn = res.get("crn", "")
                
                # Instructor update (if any section has a name, use it)
                if instructor and instructor != "Staff":
                    instructor_summary = instructor
                
                # Add to sections list
                sections.append({
                    "number": section_no,
                    "type": section_type,
                    "status": status,
                    "meetings": meetings,
                    "instructor": instructor if instructor else "Staff",
                    "crn": crn
                })
                
                # Build a simple string summary for backward compatibility / simple display
                if meetings:
                    schedule_summary.append(f"{section_type} {section_no}: {meetings}")

            return {
                "schedule": "; ".join(schedule_summary) if schedule_summary else "TBA",
                "instructor": instructor_summary,
                "sections": sections
            }
            
        except Exception as e:
            print(f"Error fetching schedule for {course_id}: {e}")
            return None

    def fetch_details(self, search_result, term):
        try:
            payload = {
                "group": f"code:{search_result['code']}",
                "key": search_result.get("key", ""),
                "srcdb": term,
                "matched": f"crn:{search_result.get('crn', '')}"
            }
            res = requests.post(DETAILS_URL, headers=HEADERS, json=payload, timeout=3)
            if res.status_code == 200:
                return json.loads(res.text)
        except:
            pass
        return None
