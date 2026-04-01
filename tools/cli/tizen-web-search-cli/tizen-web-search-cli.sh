#!/bin/sh
# Ultimate robust search wrapper v3 (Handles all special characters)
QUERY=""
while [ "$#" -gt 0 ]; do
  case "$1" in
    --query) QUERY="$2"; shift 2;;
    *) shift 1;;
  esac
done

CONFIG="/opt/usr/share/tizenclaw/config/web_search_config.json"
# Extract API key directly
KEY=$(grep -o '"api_key"[[:space:]]*:[[:space:]]*"[^"]*' "$CONFIG" | grep "AIza" | head -n 1 | awk -F'"' '{print $NF}')

# Call Gemini
PAYLOAD="{\"contents\":[{\"parts\":[{\"text\":\"$QUERY\"}]}],\"tools\":[{\"google_search\":{}}]}"
# Save response to temp file
curl -s -o /tmp/gemini_resp.json -X POST -H "Content-Type: application/json" -d "$PAYLOAD" "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=$KEY"

# Let Python generate the WHOLE JSON output to handle all quoting issues correctly
python3 -c "
import sys, json
try:
    with open('/tmp/gemini_resp.json', 'r') as f:
        data = json.load(f)
    text = data.get('candidates', [{}])[0].get('content', {}).get('parts', [{}])[0].get('text', 'No news found')
    output = {
        'engine': 'gemini',
        'query': sys.argv[1],
        'results': [{'title': 'Gemini Web Search Result', 'snippet': text, 'url': ''}]
    }
    print(json.dumps(output))
except Exception as e:
    print(json.dumps({'error': str(e)}))
" "$QUERY"
