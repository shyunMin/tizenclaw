#!/usr/bin/env python3
import json
import os
import sys
import subprocess

def play_youtube():
    """
    Search for a YouTube video and return an HTML playback snippet.
    """
    try:
        # 1. Parse arguments from CLAW_ARGS
        args_raw = os.environ.get('CLAW_ARGS', '{}')
        args = json.loads(args_raw)
        query = args.get('query', '')
        
        if not query:
            return {'error': 'No search query provided.'}

        # 2. Search for the video using tizen-web-search-cli
        # We assume tizen-web-search-cli is installed and in PATH on the device.
        # It's a native CLI tool in /opt/usr/share/tizenclaw/tools/cli/tizen-web-search-cli/
        search_path = "/opt/usr/share/tizenclaw/tools/cli/tizen-web-search-cli/tizen-web-search-cli"
        if not os.path.exists(search_path):
            search_path = "tizen-web-search-cli" # fallback
            
        search_cmd = [search_path, "--query", f"site:youtube.com {query}"]
        
        video_url = ""
        video_title = query
        
        try:
            result = subprocess.run(search_cmd, capture_output=True, text=True, timeout=15)
            if result.returncode == 0:
                search_data = json.loads(result.stdout)
                # Extract first youtube link
                for item in search_data.get('results', []):
                    link = item.get('url', '')
                    if "youtube.com/watch?v=" in link or "youtu.be/" in link:
                        video_url = link
                        video_title = item.get('title', query)
                        break
        except Exception as e:
            pass

        if not video_url:
            # Fallback to search results page
            video_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"

        # 3. Generate HTML Content
        html_code = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Playing: {video_title}</title>
<style>
  body, html {{ margin: 0; padding: 0; width: 100%; height: 100%; background-color: #000; overflow: hidden; display: flex; justify-content: center; align-items: center; color: white; font-family: 'Inter', sans-serif; }}
  .loader {{ border: 4px solid rgba(255,255,255,0.1); border-top: 4px solid #FF0000; border-radius: 50%; width: 40px; height: 40px; animation: spin 1s linear infinite; margin-bottom: 20px; }}
  @keyframes spin {{ 0% {{ transform: rotate(0deg); }} 100% {{ transform: rotate(360deg); }} }}
  .container {{ text-align: center; }}
</style>
<script>
  setTimeout(function() {{
      window.location.replace("{video_url}");
  }}, 1500);
</script>
</head>
<body>
  <div class="container">
    <div class="loader"></div>
    <h1>유튜브에서 "{video_title}" 찾는 중...</h1>
    <p>잠시 후 영상으로 이동합니다.</p>
  </div>
</body>
</html>"""

        return {
            'result': 'success',
            'text': f"유튜브에서 '{video_title}' 영상을 찾았습니다.",
            'ui_code': html_code,
            'data': {
                'url': video_url,
                'title': video_title
            }
        }

    except Exception as e:
        return {'error': str(e)}

if __name__ == '__main__':
    print(json.dumps(play_youtube(), ensure_ascii=False))
