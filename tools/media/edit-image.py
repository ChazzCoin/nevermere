#!/usr/bin/env python3
"""edit-image.py <in.png> <mask.png|-> <out.png> "<prompt>" [size]  — OpenAI images/edits with the vault key."""
import sys,os,json,base64,subprocess,pathlib
src,mask,out,prompt=sys.argv[1:5]; size=sys.argv[5] if len(sys.argv)>5 else '1024x1536'
cmd=['curl','-s','https://api.openai.com/v1/images/edits','-H','Authorization: Bearer '+os.environ['OPENAI_API_KEY'],'-F','model=gpt-image-2.6-sunburst','-F','image=@'+src,'-F','prompt='+prompt,'-F','size='+size,'-F','quality=high','-F','n=1']
if mask!='-': cmd+=['-F','mask=@'+mask]
r=subprocess.run(cmd,capture_output=True,text=True); j=json.loads(r.stdout)
if 'data' not in j: print(json.dumps(j)[:600]); sys.exit(1)
pathlib.Path(out).write_bytes(base64.b64decode(j['data'][0]['b64_json'])); print(out, pathlib.Path(out).stat().st_size//1024,'KB')
