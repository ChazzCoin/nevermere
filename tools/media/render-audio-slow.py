#!/usr/bin/env python3
"""Render scene files to narrated m4a with OpenAI gpt-audio-1.5, verbatim-checked; calm slow read (Chazz 2026-12-22).
usage: render-audio-slow.py <voice> <out_dir> <scene.md> [...]   (needs OPENAI_API_KEY in env; uses curl)"""
import sys, re, json, pathlib, subprocess, base64, difflib, concurrent.futures as cf
VOICE = sys.argv[1]; OUT = pathlib.Path(sys.argv[2]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
INSTR = ("You are an audiobook narrator. Read the user's text aloud VERBATIM, every word in order, nothing added, "
         "nothing omitted, no commentary. Voice: a seventeen-year-old boy from the American South writing in his "
         "journal a year later, looking back. Calm and slow. A measured, unhurried pace throughout, never rushed. "
         "Honor the punctuation: a real pause at every period, a shorter one at every comma, a held beat at a dash "
         "or an ellipsis, a longer silence at a paragraph break, and a full stop of breath at a section break. Let "
         "the pauses carry the emotion; do not raise the voice or dramatize. Low, intimate, confessional, slightly wry. "
         "Read headers plainly as chapter titles, then pause.")
def prep(path):
    t = re.sub(r"<!--.*?-->", "", pathlib.Path(path).read_text(), flags=re.S); out=[]
    for l in t.splitlines():
        if l.startswith("#"): out.append(l.lstrip("# ").replace("*","").replace("—",", ")+"."); continue
        if l.strip()=="---": continue
        out.append(l.replace("**","").replace("*",""))
    txt = re.sub(r"\n{3,}","\n\n","\n".join(out))
    paras=[p.strip() for p in txt.split("\n\n") if p.strip()]; chunks,cur=[],""
    for p in paras:
        if len(cur)+len(p)+2>3500 and cur: chunks.append(cur); cur=p
        else: cur=(cur+"\n\n"+p) if cur else p
    if cur: chunks.append(cur)
    return chunks
norm=lambda s: re.sub(r"[^a-z0-9 ]"," ",s.lower().replace("\n"," ")).split()
def tts(chunk, tag):
    body={"model":"gpt-audio-1.5","modalities":["text","audio"],"audio":{"voice":VOICE,"format":"wav"},
          "messages":[{"role":"system","content":INSTR},{"role":"user","content":chunk}]}
    jf=OUT/f".{tag}.json"; jf.write_text(json.dumps(body))
    ratio=0.0
    for attempt in range(3):
        r=subprocess.run(["curl","-s","https://api.openai.com/v1/chat/completions","-H","Authorization: Bearer "+__import__("os").environ["OPENAI_API_KEY"],
                          "-H","Content-Type: application/json","-d","@"+str(jf)],capture_output=True,text=True,timeout=600)
        try:
            j=json.loads(r.stdout)
        except Exception: continue
        if "error" in j:
            raise RuntimeError(f"{tag}: API error {j['error'].get('code')}: {j['error'].get('message')}")
        try:
            a=j["choices"][0]["message"]["audio"]
        except Exception: continue
        ratio=difflib.SequenceMatcher(None,norm(chunk),norm(a.get("transcript",""))).ratio()
        if ratio>=0.98:
            wf=OUT/f".{tag}.wav"; wf.write_bytes(base64.b64decode(a["data"])); jf.unlink(); return wf, ratio
    raise RuntimeError(f"{tag}: verbatim check failed after 3 tries (last ratio {ratio:.3f})")
for scene in sys.argv[3:]:
    name=pathlib.Path(scene).stem; chunks=prep(scene)
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        res=list(ex.map(lambda ic: tts(ic[1], f"{name}-{ic[0]:02d}"), enumerate(chunks)))
    lst=OUT/f".{name}.txt"; lst.write_text("".join(f"file '{w}'\n" for w,_ in res))
    m4a=OUT/f"{name}.m4a"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",str(lst),"-ac","1","-c:a","aac","-b:a","40k",str(m4a)],check=True)
    for w,_ in res: w.unlink()
    lst.unlink()
    dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(m4a)],capture_output=True,text=True).stdout.strip() or 0)
    print(f"{name}: {len(chunks)} chunks, min ratio {min(r for _,r in res):.3f}, {int(dur//60)}:{int(dur%60):02d}, {m4a.stat().st_size/1048576:.1f} MB", flush=True)
