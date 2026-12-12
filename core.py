# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import hashlib,os,stat
def name(x):
    if not isinstance(x,str) or len(x)>240 or not all(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,80}",p) and not p.endswith(".") for p in x.split("/")):raise ValueError("portable path required")
    return x
def run(d):
    files=[];seen=set();total=0
    for x in rows(d["files"],1000):
        n=name(x["path"]);size=num(x["bytes"],0,16*1024**3);sha=x["sha256"]
        if n.casefold() in seen or not isinstance(sha,str) or not re.fullmatch(r"[a-f0-9]{64}",sha):raise ValueError("invalid entry")
        seen.add(n.casefold());total+=size;files.append({"path":n,"bytes":size,"sha256":sha})
    if total>64*1024**3:raise ValueError("size limit")
    return {"files":sorted(files,key=lambda x:x["path"]),"expected_bytes":total}
def verify(d,directory):
    p=run(d);root=Path(directory).resolve(strict=True)
    if not root.is_dir():raise ValueError("directory required")
    actual=set();bad=[]
    for base,dirs,files in os.walk(root,followlinks=False):
        for v in dirs:
            q=Path(base)/v;s=q.lstat()
            if q.is_symlink() or getattr(s,"st_file_attributes",0)&0x400:raise ValueError("reparse directory")
        for v in files:
            q=Path(base)/v;actual.add(name(q.relative_to(root).as_posix()))
            if len(actual)>1000:raise ValueError("inventory limit")
    out=[]
    for e in p["files"]:
        n=e["path"];q=root/n;state="ok"
        if n not in actual:state="missing"
        else:
            s=q.lstat()
            if not stat.S_ISREG(s.st_mode) or getattr(s,"st_file_attributes",0)&0x400:state="nonregular"
            elif s.st_size!=e["bytes"]:state="size_mismatch"
            else:
                h=hashlib.sha256();count=0
                with q.open("rb") as f:
                    for b in iter(lambda:f.read(1048576),b""):
                        count+=len(b)
                        if count>e["bytes"]:raise ValueError("file grew")
                        h.update(b)
                after=q.lstat()
                if count!=e["bytes"] or after.st_mtime_ns!=s.st_mtime_ns or after.st_size!=s.st_size:state="changed"
                elif h.hexdigest()!=e["sha256"]:state="digest_mismatch"
        out.append({"path":n,"state":state})
    extra=sorted(actual-{x["path"] for x in p["files"]})
    return {"complete":not extra and all(x["state"]=="ok" for x in out),"files":out,"extra":extra}
