#!/usr/bin/env python3
"""edit-image-multi.py <out.png> <size> <prompt-file.md> <in1.png> [in2.png ...]  — OpenAI images/edits, several reference images, no mask.
Prompt = the '## Main prompt' section of the md file."""
import sys,os,json,base64,subprocess,pathlib,re
out,size,pf=sys.argv[1:4]; ins=sys.argv[4:]
txt=pathlib.Path(pf).read_text(); m=re.search(r'## Main prompt\n(.*?)(?:\n## |\Z)',txt,re.S); prompt=(m.group(1) if m else txt).strip()
cmd=['curl','-s','https://api.openai.com/v1/images/edits','-H','Authorization: Bearer '+os.environ['OPENAI_API_KEY'],'-F','model=gpt-image-2.6-sunburst','-F','prompt='+prompt,'-F','size='+size,'-F','quality=high','-F','n=1']
for i in ins: cmd+=['-F','image[]=@'+i]
r=subprocess.run(cmd,capture_output=True,text=True); j=json.loads(r.stdout)
if 'data' not in j: print(json.dumps(j)[:600]); sys.exit(1)
pathlib.Path(out).write_bytes(base64.b64decode(j['data'][0]['b64_json'])); print(out, pathlib.Path(out).stat().st_size//1024,'KB')
