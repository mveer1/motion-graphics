import subprocess,re,statistics
roots={'a':'198.41.0.4','b':'170.247.170.2','c':'192.33.4.12','d':'199.7.91.13','e':'192.203.230.10','f':'192.5.5.241','g':'192.112.36.4','h':'198.97.190.53','i':'192.36.148.17','j':'192.58.128.30','k':'193.0.14.129','l':'199.7.83.42','m':'202.12.27.33'}
def qt(ip,name="www.example.com",extra=()):
    out=subprocess.run(["dig",f"@{ip}","+norec","+nodnssec","+time=3","+tries=1",name,"A",*extra],capture_output=True,text=True).stdout
    m=re.search(r"Query time: (\d+) msec",out); return int(m.group(1)) if m else None
print("root letters, median of 7:")
res={}
for l,ip in roots.items():
    v=[x for x in (qt(ip) for _ in range(7)) if x is not None]
    res[l]=statistics.median(v) if v else None
    print(f"  {l}.root-servers.net {ip:16s} median {res[l]} ms  (n={len(v)})")
vals=[v for v in res.values() if v]
print("fastest",min(vals),"slowest",max(vals),"median",statistics.median(vals))
print("authoritative hera 108.162.192.162, 12x:")
v=[x for x in (qt("108.162.192.162") for _ in range(12)) if x is not None]; print("  median",statistics.median(v),min(v),max(v),len(v))
print("elliott:"); print(subprocess.run(["dig","+short","elliott.ns.cloudflare.com"],capture_output=True,text=True).stdout.strip())
