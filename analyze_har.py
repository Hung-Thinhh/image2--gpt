import json
import re

with open('chatgpt1.com.har', 'r', encoding='utf-8') as f:
    har = json.load(f)

entries = har['log']['entries']
for i, e in enumerate(entries):
    resp = e.get('response', {})
    if 'content' in resp and 'text' in resp['content']:
        text = resp['content']['text']
        if 'tool_invoked' in text or 't2uay3k.sj1i4kz' in text:
            print(f"--- Found SSE stream in Entry {i} ---")
            for line in text.split('\n'):
                if line.startswith('data: '):
                    try:
                        data = json.loads(line[6:])
                        if 'v' in data and isinstance(data['v'], dict):
                            msg = data['v'].get('message', {})
                            author = msg.get('author', {})
                            if author.get('role') == 'tool':
                                content = msg.get('content', {})
                                print(f"TOOL MSG: {msg.get('status')} - Content: {str(content)[:150]}")
                            elif author.get('role') == 'assistant':
                                content = msg.get('content', {})
                                if 'text' in content:
                                    text_data = content['text']
                                    if '{"' in text_data and 'prompt' in text_data:
                                        print(f"ASST PROMPT: {text_data}")
                    except Exception as ex:
                        pass

