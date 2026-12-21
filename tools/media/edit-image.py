#!/usr/bin/env python3
"""edit-image.py <in.png> <mask.png|-> <out.png> "<prompt>" [size]  — OpenAI images/edits with the vault key.
Streams (SSE) since 2026-12-21: a gateway on this network cuts idle responses at ~30 s, and high-quality edits run
longer than that. Mask: PNG the size of the image; transparent (alpha 0) where the model may paint."""
import sys,os,json,base64,subprocess,pathlib
src,mask,out,prompt=sys.argv[1:5]; size=sys.argv[5] if len(sys.argv)>5 else '1024x1536'
cmd=['curl','-s','-N','--http1.1','https://api.openai.com/v1/images/edits','-H','Authorization: Bearer '+os.environ['OPENAI_API_KEY'],
     '-F','model=gpt-image-2.6-sunburst','-F','image=@'+src,'-F','prompt='+prompt,'-F','size='+size,'-F','quality=high','-F','n=1',
     '-F','stream=true','-F','partial_images=2']
if mask!='-': cmd+=['-F','mask=@'+mask]
r=subprocess.run(cmd,capture_output=True,text=True)
done=[l for l in r.stdout.split('\n') if l.startswith('data:') and '.completed"' in l]
if not done:
    try:
        j=json.loads(r.stdout)
        if 'error' in j: sys.exit(f"{out}: {j['error'].get('code')}: {str(j['error'].get('message'))[:300]}")
    except json.JSONDecodeError: pass
    sys.exit(f"{out}: no completed event (curl rc {r.returncode}): {r.stdout[:300]!r} {r.stderr[:200]!r}")
j=json.loads(done[-1][5:].strip())
pathlib.Path(out).write_bytes(base64.b64decode(j['b64_json'])); print(out, pathlib.Path(out).stat().st_size//1024,'KB')
