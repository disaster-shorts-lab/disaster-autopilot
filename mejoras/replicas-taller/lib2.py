import json,sys
R='/home/claude/disaster-autopilot/'
def places(new):
    p=R+'cutaway/render/src/kit_places.json'; k=json.load(open(p)); names={x['name'] for x in new}
    bad=names&set(json.load(open('/home/claude/work2/main_names.json'))); assert not bad,bad
    k['places']=[x for x in k['places'] if x['name'] not in names]+new
    json.dump(k,open(p,'w'),ensure_ascii=False,indent=1)
    p=R+'cutaway/spec.json'; t=open(p).read(); a='\n  ],\n  "info_tones"'; assert t.count(a)==1
    add=''.join(',\n    "toon_%s"'%x['name'] for x in new if '"toon_%s"'%x['name'] not in t)
    if add: open(p,'w').write(t.replace(a,add+a))
def A(who,x,z,ry=0,seq=None,**kw):
    d={"who":who,"keep":True}; d.update(kw)
    for q in seq or []:
        if q.get("pose")=="phone" and q.get("prop") in (None,"none") and not q.pop("empty",None): q["prop"]="smartphone"
    if seq: d["seq"]=seq
    return ["actor",x,z,ry,d]
def cam(x,z,y,d,ry=0,pitch=0.04,**kw):
    o={"focus":True,"y":y,"pitch":pitch,"d":d}; o.update(kw); return ["plano",x,z,ry,o]
def M(who='earl',x=0.5,**kw):
    d={"type":"mascot","who":who,"x":x,"pose":"stand","mood":"neutral"}; d.update(kw); return d
def B(on,bg,g=None,head="",hi="",**kw):
    d={"head":head,"hi":hi,"graphic":g or [M()],"on":on,"bg":"toon_"+bg,"insert":"plano","nudge":False}; d.update(kw); return d
def S(i,nar,beats,**kw):
    d={"id":f"s{i}","narration":nar,"framing":True,"pace":"fast","hard_cut":True,"visual":{"kind":"info","bg":beats[0]["bg"],"transition":"cut","beats":beats}}; d.update(kw); return d
def EP(eid,title,scenes,**kw):
    exp={"opening":"mid_action","format":"spiral","ending":"twist","fact":"none","length":"free","pov":"second","joke":"escalation","pace":"fast","music":"comedy","topic":"us_satire","title":"what_if","cast":"crowd","upgrade":"none","camera":"normal","frame":"none","hud":"none","captions":"karaoke","mix":"loud","places":"many"}
    exp.update(kw.pop('exp',{}))
    ep={"episode_id":eid,"title":title,"style":"infographic","part":1,"parts":1,"pillar":"comedy","music":"comedy","tune":"golpe","format":"humor","upgrades":[],"captions_style":"karaoke","auto_gags":False,"auto_hour":False,"hics":False,"exp":exp,"scenes":scenes,"characters":[],"claims":[],"sources":[],"written_by":"claude","variety_exception":"Luis 12-12-2026: solo vídeos de humor (mismo estilo y pilar); 3 al día por canal","end_hold":1.0}
    ep.update(kw); json.dump(ep,open(R+f'episodes/{eid}.json','w'),ensure_ascii=False,indent=1)
    sys.path.insert(0,R); from cutaway.engine import validate
    n=sum(len(s['narration'].split()) for s in scenes); b=sum(len(s['visual']['beats']) for s in scenes)
    print('palabras',n,'beats',b)
    for e in validate.validate(ep): print('ERR',e)
    for a in validate.advice(ep): print('aviso',a)
