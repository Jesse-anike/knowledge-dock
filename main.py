from __future__ import annotations
import argparse,math,re,json
from collections import Counter
from pathlib import Path
from ai_client import complete
STOP={"the","and","for","with","from","that","this","what","how","when","where","who","are","was","were","you","your","into","about","does","can"}
def words(s): return [x for x in re.findall(r"[a-z0-9]+",s.lower()) if len(x)>2 and x not in STOP]
def passages(path: Path):
 docs=[]
 if not path.exists(): return docs
 for file in sorted(path.rglob("*")):
  if file.is_file() and file.suffix.lower() in {".txt",".md"}:
   text=file.read_text(encoding="utf-8",errors="replace")
   for i,chunk in enumerate([x.strip() for x in re.split(r"\n\s*\n",text) if x.strip()],1): docs.append({"source":str(file.relative_to(path)),"passage":chunk,"tokens":words(chunk)})
 return docs
def search(path: Path,query: str,top_k=3):
 docs=passages(path); q=set(words(query)); df=Counter(t for d in docs for t in set(d["tokens"])); n=max(len(docs),1); scored=[]
 for d in docs:
  counts=Counter(d["tokens"]); score=sum((1+math.log(counts[t]))*math.log(1+n/(1+df[t])) for t in q if counts[t])
  if score>0: scored.append({"source":d["source"],"passage":d["passage"],"score":round(score,4)})
 return sorted(scored,key=lambda x:x["score"],reverse=True)[:max(0,top_k)]
def ask(path: Path,question: str,top_k=4):
 hits=search(path,question,top_k)
 if not hits: return {"answer":"I could not find relevant evidence in the indexed documents.","sources":[]}
 context="\n\n".join(f"[{i+1}] {x['source']}: {x['passage']}" for i,x in enumerate(hits))
 return {"answer":None,"evidence":context,"sources":sorted({x["source"] for x in hits})}
def ai_answer(path: Path,question: str,top_k=4) -> str:
 result=ask(path,question,top_k)
 if not result["sources"]: return result["answer"]
 prompt="Answer the question using only the evidence below. Cite claims with [1], [2], etc. If evidence does not contain the answer, say so.\nQUESTION: "+question+"\nEVIDENCE:\n"+result["evidence"]
 return complete(prompt,"You are a source-grounded knowledge assistant. Never add outside facts.")
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); q=s.add_parser("search"); q.add_argument("folder"); q.add_argument("question"); q.add_argument("--top-k",type=int,default=3); a=s.add_parser("ask"); a.add_argument("folder"); a.add_argument("question"); a.add_argument("--ai",action="store_true"); a.add_argument("--top-k",type=int,default=4); x=p.parse_args(); folder=Path(x.folder)
 if x.cmd=="search": print(json.dumps(search(folder,x.question,x.top_k),indent=2))
 else:
  if not x.ai: print(json.dumps(ask(folder,x.question,x.top_k),indent=2))
  else: print(ai_answer(folder,x.question,x.top_k))
if __name__=="__main__":main()
