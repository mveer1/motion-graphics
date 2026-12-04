import subprocess, re, statistics, random, string, sys
def qt(server, name, rec=False, typ="A"):
    args=["dig", f"@{server}", "+nodnssec","+time=3","+tries=1", name, typ] + ([] if rec else ["+norec"])
    out=subprocess.run(args,capture_output=True,text=True).stdout
    m=re.search(r"Query time: (\d+) msec",out)
    return int(m.group(1)) if m else None
def rnd(): return ''.join(random.choices(string.ascii_lowercase,k=12))
res={}
def run(label, fn, n=12):
    vals=[v for v in (fn() for _ in range(n)) if v is not None]
    res[label]=(statistics.median(vals), min(vals), max(vals), len(vals))
    print(f"{label:38s} median {statistics.median(vals):6.1f} ms  min {min(vals)}  max {max(vals)}  n={len(vals)}", flush=True)
run("root a.root (198.41.0.4)", lambda: qt("198.41.0.4","www.example.com"))
run("root k.root (193.0.14.129)", lambda: qt("193.0.14.129","www.example.com"))
run(".com a.gtld (192.5.6.30)", lambda: qt("192.5.6.30","www.example.com"))
run("example.com auth hera.ns.cloudflare", lambda: qt("108.162.192.0".replace("108.162.192.0","173.245.58.114"),"www.example.com"))
run("1.1.1.1 cached (www.example.com)", lambda: qt("1.1.1.1","www.example.com",rec=True))
run("1.1.1.1 cold (random.example.com)", lambda: qt("1.1.1.1",rnd()+".example.com",rec=True))
run("8.8.8.8 cached (www.example.com)", lambda: qt("8.8.8.8","www.example.com",rec=True))
run("8.8.8.8 cold (random.example.com)", lambda: qt("8.8.8.8",rnd()+".example.com",rec=True))
run("8.8.8.8 cold (random.example.org)", lambda: qt("8.8.8.8",rnd()+".example.org",rec=True))
