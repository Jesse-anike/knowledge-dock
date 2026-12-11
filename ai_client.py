"""Minimal OpenAI-compatible chat-completions client."""
from __future__ import annotations
import json,os,urllib.error,urllib.request
def complete(prompt: str,system: str="You are a helpful assistant.",temperature: float=0.2)->str:
 key=os.getenv("AI_API_KEY");base=os.getenv("AI_API_BASE_URL","https://api.openai.com/v1").rstrip("/");model=os.getenv("AI_MODEL","gpt-4o-mini")
 if not key: raise RuntimeError("Set AI_API_KEY to enable the optional LLM feature.")
 payload={"model":model,"temperature":temperature,"messages":[{"role":"system","content":system},{"role":"user","content":prompt}]}
 req=urllib.request.Request(base+"/chat/completions",data=json.dumps(payload).encode(),headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"},method="POST")
 try:
  with urllib.request.urlopen(req,timeout=45) as res:data=json.loads(res.read().decode())
  return data["choices"][0]["message"]["content"]
 except urllib.error.HTTPError as e:raise RuntimeError(f"LLM API returned HTTP {e.code}: {e.read().decode(errors='replace')[:500]}") from e
 except (urllib.error.URLError,TimeoutError,KeyError,IndexError,json.JSONDecodeError) as e:raise RuntimeError(f"LLM request failed: {e}") from e
