"""Aleja la cámara de los planos en que el ensayo ve caras cortadas. aleja.py <id corto> <n.º de constructor> [rondas]. Guarda ajustes-<n>.json (sitio: factor), que lee lib2.places."""
import sys,json,subprocess,os
sys.path.insert(0,'/home/claude/disaster-autopilot'); os.chdir('/home/claude/disaster-autopilot')
from pathlib import Path
from cutaway.engine import ensayo as E
eid,n=sys.argv[1],sys.argv[2]; R=int(sys.argv[3]) if len(sys.argv)>3 else 3; J=f'/home/claude/work2/ajustes-{n}.json'
adj=json.load(open(J)) if os.path.exists(J) else {}
for k in range(R+1):
    lock=open('/tmp/lib2.lock','w'); import fcntl; fcntl.flock(lock,fcntl.LOCK_EX); subprocess.run(['python3',f'v{n}.py'],cwd='/home/claude/work2',check=True,capture_output=True); lock.close()
    p=E.props_for(Path(f'episodes/2026-12-31-{eid}-01-en.json')); props=json.load(open(p)); rows=E.rehearse(p,Path(str(p)+'.jsonl')); r=E.report(props,rows)
    spans=[]
    for s in props['scenes']:
        B=s['visual']['beats']
        for i,b in enumerate(B): spans.append((int(s['start']+b['at']*30),b['bg'].replace('toon_','')))
    spans.sort(); site=lambda f:[b for a,b in spans if a<=f+1][-1]
    bad={}
    for f,c,who,w in r['faces']:
        if c>=9: bad[site(f)]=max(bad.get(site(f),0),c)
    print('ronda',k,'cuerpos',len(r['bodies']),'saltos',len(r['camera']['jumps']),'golpes',len(r['pops']),'caras',len(r['faces']),bad,flush=True)
    for q in r['bodies']+[]: print('  cuerpo',q['who'],q['part'],q['piece'],q['cm'],site(q['f']))
    if k==R or not bad: break
    for b,c in bad.items(): adj[b]=round(min(1.42,adj.get(b,1)*(1.07 if c<20 else 1.12)),3)
    json.dump(adj,open(J,'w'))
