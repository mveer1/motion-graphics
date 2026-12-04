import subprocess, re, statistics
runs=[]
for i in range(10):
    out=subprocess.run(["dig","+trace","+nodnssec","+time=3","+tries=1","@1.1.1.1","www.example.com","A"],capture_output=True,text=True).stdout
    hops=re.findall(r"Received (\d+) bytes from ([^\s#]+)#53\(([^)]*)\) in (\d+) ms",out)
    runs.append(hops)
    if i==0: print(out[:3500])
print("hops per run:",[len(r) for r in runs])
for idx in range(4):
    vals=[int(r[idx][3]) for r in runs if len(r)>idx]
    names={r[idx][2] for r in runs if len(r)>idx}
    print(idx, "median",statistics.median(vals),"min",min(vals),"max",max(vals), sorted(names)[:4])
tot=[sum(int(h[3]) for h in r) for r in runs if len(r)==4]
print("totals",tot,"median",statistics.median(tot))
