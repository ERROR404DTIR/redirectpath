#!/usr/bin/env python3
"""Trace an HTTP redirect chain without hiding intermediate responses."""
from __future__ import annotations
import argparse, json, urllib.error, urllib.parse, urllib.request

class Recorder(urllib.request.HTTPRedirectHandler):
    def __init__(self, limit: int):
        super().__init__(); self.limit = limit; self.steps = []; self.seen = set()
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        self.steps.append({"status": code, "from": req.full_url, "to": newurl})
        if newurl in self.seen: raise RuntimeError(f"Redirect loop detected at {newurl}")
        self.seen.add(newurl)
        if len(self.steps) > self.limit: raise RuntimeError(f"Redirect limit ({self.limit}) exceeded")
        return super().redirect_request(req, fp, code, msg, headers, newurl)

def validate_url(url: str) -> None:
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("Provide an absolute http:// or https:// URL.")

def trace(url: str, limit: int = 10, timeout: float = 10) -> dict:
    validate_url(url)
    if limit < 0 or timeout <= 0: raise ValueError("Limit must be non-negative and timeout must be positive.")
    recorder = Recorder(limit); recorder.seen.add(url)
    opener = urllib.request.build_opener(recorder)
    request = urllib.request.Request(url, headers={"User-Agent":"RedirectPath/1.0"}, method="GET")
    try:
        with opener.open(request, timeout=timeout) as response: final_url, status = response.geturl(), response.status
    except urllib.error.HTTPError as exc: final_url, status = exc.geturl(), exc.code
    except (urllib.error.URLError, TimeoutError, OSError) as exc: raise RuntimeError(f"Request failed: {exc}") from exc
    return {"start":url,"final":final_url,"status":status,"redirects":recorder.steps}

def main() -> int:
    p=argparse.ArgumentParser(description="Trace a URL's redirect chain.")
    p.add_argument("url"); p.add_argument("--limit",type=int,default=10); p.add_argument("--timeout",type=float,default=10); p.add_argument("--json",action="store_true")
    a=p.parse_args()
    try: result=trace(a.url,a.limit,a.timeout)
    except (ValueError,RuntimeError) as exc: p.error(str(exc))
    if a.json: print(json.dumps(result,indent=2))
    else:
        for i,s in enumerate(result["redirects"],1): print(f"{i}. HTTP {s['status']}  {s['from']} -> {s['to']}")
        print(f"Final: HTTP {result['status']} {result['final']}")
    return 0
if __name__=="__main__": raise SystemExit(main())
