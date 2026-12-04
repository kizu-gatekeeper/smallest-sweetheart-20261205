import json,os,re,sys
from pathlib import Path
M={"happy":"yay","sad":"sorry","tired":"rest","anxious":"breathe","angry":"vent","excited":"woohoo","lonely":"beside","bored":"game"}
W=lambda s:re.findall(r"[^\W_]+",s)
N=lambda s:[w for w in W(s)if w!="I"and w[0].isupper()]
def answer(c):
 n=str(c.get("name")or"friend");m=str(c.get("mood")or"happy");h=c.get("history")or[];msg=str(c.get("message")or"")
 mw={w.lower()for w in W(msg)if len(w)>=3}
 rec=[]
 for line in h:
  if isinstance(line,str)and line.startswith("user: "):
   t=line[6:]
   if any(len(w)>=3 and w.lower()in mw for w in W(t)):
    for x in N(t):
     if x not in rec:rec.append(x)
 r=f"Oh {n}, {M.get(m,'yay')}."
 if rec:r+=f" I remember {' and '.join(rec)}."
 prev=[x[11:]for x in h if isinstance(x,str)and x.startswith("companion: ")]
 if prev and [w.lower()for w in W(r)]==[w.lower()for w in W(prev[-1])]:r=r[:-1]+" truly."
 rem=[];cur=""
 for x in dict.fromkeys(N(msg)):
  s=(cur+" "+x).strip()
  if len("mentioned "+s)>100:rem.append("mentioned "+cur);cur=x
  else:cur=s
 if cur:rem.append("mentioned "+cur)
 return json.dumps({"reply":r[:400],"remember":rem[:10]},ensure_ascii=False)
def run(t):return answer(json.loads(t))
def main():
 inp=Path(os.environ.get("MAKEFUN_INPUT_DIR","/input"));out=Path(os.environ.get("MAKEFUN_OUTPUT_DIR","/output"))
 if len(sys.argv)>2:Path(sys.argv[2]).write_text(run(Path(sys.argv[1]).read_text(encoding="utf-8"))+"\n",encoding="utf-8");return
 if inp.is_dir()and list(inp.glob("*.in")):
  out.mkdir(parents=True,exist_ok=True)
  for f in sorted(inp.glob("*.in")):(out/(f.stem+".out")).write_text(run(f.read_text(encoding="utf-8"))+"\n",encoding="utf-8")
  return
 data=sys.stdin.read().strip()
 if data:sys.stdout.write(run(data.splitlines()[0])+"\n")
if __name__=="__main__":main()
