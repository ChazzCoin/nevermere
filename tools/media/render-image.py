#!/usr/bin/env python3
"""render-image.py <prompt.md> <out.png> [size]  — takes the '## Main prompt' section of a visual/prompts file,
sends it to gpt-image-2.6-sunburst via curl (OPENAI_API_KEY in env), saves the PNG. Never prints the key."""
import sys,re,json,base64,pathlib,subprocess,os
src,out=pathlib.Path(sys.argv[1]),pathlib.Path(sys.argv[2]); size=sys.argv[3] if len(sys.argv)>3 else "1536x1024"
t=src.read_text(); m=re.search(r'## Main prompt.*?\n\n(.*?)\n\n## ',t,re.S) or re.search(r'## Main prompt.*?\n\n(.*)',t,re.S)
prompt=re.sub(r'\s+',' ',m.group(1)).strip()
req=out.with_suffix('.req.json'); req.write_text(json.dumps({"model":"gpt-image-2.6-sunburst","prompt":prompt,"size":size,"quality":"high","n":1,"stream":True,"partial_images":3}))
# Streaming (SSE) keeps the connection alive: a gateway on this network cuts idle responses at ~30 s (2026-12-20), which killed every high-quality render.
r=subprocess.run(["curl","-s","-N","--http1.1","https://api.openai.com/v1/images/generations","-H","Authorization: Bearer "+os.environ["OPENAI_API_KEY"],"-H","Content-Type: application/json","-d","@"+str(req)],capture_output=True,text=True)
req.unlink()
done=[l for l in r.stdout.split('\n') if l.startswith('data:') and '"image_generation.completed"' in l]
if not done:
    try:
        j=json.loads(r.stdout)
        if 'error' in j: sys.exit(f"{out.name}: {j['error'].get('code')}: {str(j['error'].get('message'))[:200]}")
    except json.JSONDecodeError: pass
    sys.exit(f"{out.name}: no completed event (curl rc {r.returncode}): {r.stdout[:200]!r} {r.stderr[:200]!r}")
j=json.loads(done[-1][5:].strip())
out.write_bytes(base64.b64decode(j['b64_json'])); print(f"{out.name}: {out.stat().st_size//1024} KB, {j.get('usage',{}).get('output_tokens')} image tokens")
