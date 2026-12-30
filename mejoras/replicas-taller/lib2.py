import json,sys
R='/home/claude/disaster-autopilot/'
def _w(p,t):
    import os
    open(p+'.tmp~','w').write(t); os.replace(p+'.tmp~',p)

AMB={"gz":("court",{"news":"studio","run":"city","drive":"highway","ask":"highway","cops":"waiting"}),
 "zq":("ship",{"sink":"beach","under":"lake","tuna":"lake","shark":"lake","tub":"beach","bed":"room","closet":"room"}),
 "zp":("city",{"work":"eatery","hug":"eatery","pay":"eatery","shop":"city","radar":"highway","beach":"beach","run":"city","park":"park","wed":"park","sec":"airport","plane":"plane","capt":"plane","wake":"plane","map":"plane","bed":"home","eggs":"kitchen","dead":"kitchen","good":"kitchen","hero":"kitchen"}),
 "mc":("eatery",{"ex":"home","boss":"office","mom":"home","ground":"home","momsing":"kitchen","die":"kitchen","doc":"hospital","town":"suburb","name":"suburb","candles":"suburb","tank":"suburb","boom":"suburb","out":"suburb","ask":"suburb"}),
 "db":("city",{"bed":"home","wait":"home","stay":"home","same":"suburb","dog":"suburb","robe":"kitchen","genius":"kitchen","saus":"kitchen","van":"suburb","pray":"car","nope":"car","work":"suburb","bark":"kitchen","parade":"fair","real":"suburb","couch":"home","please":"home","end":"suburb"}),
 "zb":("home",{"mom":"suburb"}),
 "zc":("home",{"nails":"store","oval":"store","honey":"store","dress":"suburb","shout":"suburb","knee":"suburb","cry":"suburb","march":"suburb","hand":"suburb","screws":"suburb","box":"suburb","look":"suburb","rec":"suburb","end":"suburb"}),
 "zd":("store",{"laser":"cave","pad":"cave","in":"cave","micro":"eatery","bullet":"eatery","butter":"eatery","getin":"subway","hundred":"subway","driver":"city","mom":"city","momq":"car","home":"home","phone":"home","end":"home"}),
 "ze":("highway",{"cab":"city","turn":"city","sailor":"ship","climb":"city","wind":"city","tower":"city","bang":"city","meter":"car","beach":"beach","ferry":"ship","waves":"ship","captain":"ship","calm":"ship","helm":"ship","night":"ship","crash":"beach","bill":"beach","spew":"beach","owes":"beach","hens":"farm"}),
 "zf":("suburb",{"flood":"stadium","mug":"jail","cell":"jail","pose":"jail","mates":"jail"}),
 "zg":("court",{"cop":"city","thinks":"city","show":"studio","ninety":"studio","whose":"city","dog":"car","yes":"city","blow":"city","wish":"city","cuffs":"studio","next":"studio","silent":"city","mug":"jail","team":"jail","phone":"jail","gary":"home","line":"jail","picks":"jail","hug":"jail","house":"suburb","gym":"jail","doorman":"jail","bunk":"jail","for":"jail","final":"jail"})}
def places(new):
    for x in new:
        a,d=AMB[x['name'][:2]]; x['amb']=d.get(x['name'][2:],a)
    p=R+'cutaway/render/src/kit_places.json'; k=json.load(open(p)); names={x['name'] for x in new}
    bad=names&set(json.load(open('/home/claude/work2/main_names.json'))); assert not bad,bad
    import glob
    ADJ={k2:v for f in glob.glob('/home/claude/work2/ajustes-*.json') for k2,v in json.load(open(f)).items()}
    for x in new:
        m=ADJ.get(x['name'],1)
        for q in x['props']:
            if m!=1 and q[0]=='plano':
                o=q[4]
                if 'd' in o: o['d']=round(o['d']*m,2)
                if isinstance(o.get('to'),dict) and 'd' in o['to']: o['to']['d']=round(o['to']['d']*m,2)
                for v in o.get('via') or []:
                    if 'd' in v[1]: v[1]['d']=round(v[1]['d']*m,2)
    k['places']=[x for x in k['places'] if x['name'] not in names]+new
    _w(p,json.dumps(k,ensure_ascii=False,indent=1))
    p=R+'cutaway/spec.json'; t=open(p).read(); a='\n  ],\n  "info_tones"'; assert t.count(a)==1
    add=''.join(',\n    "toon_%s"'%x['name'] for x in new if '"toon_%s"'%x['name'] not in t)
    if add: _w(p,t.replace(a,add+a))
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
    ep.update(kw); _w(R+f'episodes/{eid}.json',json.dumps(ep,ensure_ascii=False,indent=1))
    sys.path.insert(0,R); from cutaway.engine import validate
    n=sum(len(s['narration'].split()) for s in scenes); b=sum(len(s['visual']['beats']) for s in scenes)
    print('palabras',n,'beats',b)
    for e in validate.validate(ep): print('ERR',e)
    for a in validate.advice(ep): print('aviso',a)
