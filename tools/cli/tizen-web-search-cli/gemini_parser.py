import json
import sys

def parse():
    try:
        query = sys.argv[1]
        with open('/tmp/gemini_resp.json', 'r') as f:
            data = json.load(f)
        
        # Extract text content
        candidates = data.get('candidates', [])
        full_text = "No results found"
        if candidates:
            parts = candidates[0].get('content', {}).get('parts', [])
            if parts:
                full_text = parts[0].get('text', 'No text in response')
        
        # Format for TizenClaw
        output = {
            "engine": "gemini",
            "query": query,
            "results": [{
                "title": "Gemini Web Search Summary",
                "snippet": full_text,
                "url": ""
            }]
        }
        print(json.dumps(output))
    except Exception as e:
        print(json.dumps({"error": str(e)}))

if __name__ == "__main__":
    parse()
