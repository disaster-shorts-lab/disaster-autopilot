from lib2 import *
IN={"indoor":True,"dress":False,"windows":False,"walls":False,"wall":"#ffe0a8","floor":"#c07a48"}
OUT={"indoor":False,"dress":False,"life":False,"ground":"#7cc95a","floor":"#7cc95a","sky":["#4fa8ee","#cfeaff"],"horizon":"#cfeaff","walls":False,"fore":False}
def P(name,desc,props,base=IN,**kw):
    d=dict(base); d.update(kw); d.update({"name":name,"desc":desc,"props":props}); return d
def H(x,z,ry,seq,**kw): kw.setdefault("state","stoned"); return A("hero",x,z,ry,seq,**kw)
D=lambda x,z,ry,seq,**k: A("dad",x,z,ry,seq,**k)
LR=[["sofa",-0.2,-1.9,0,{"c":"#5a8ad0","w":2.8}],["plant",1.85,-1.9,0,{}],["ocean_window",0,-2.98,0,{"w":2.8,"h":1.0,"y":2.35}] if False else ["wall_art",0,-3.02,0,{"items":[["frame",-0.9,2.5,0.8,0.7,0,{"of":"horse","c":"#8a5a34"}],["clock",0.2,2.7,0.55,0.55],["frame",1.15,2.5,0.8,0.7,0,{"of":"boat","c":"#8a5a34"}]]}]]
HAND=[{"t":0,"pose":"give","mood":"neutral","prop":"none"}]
pl=[
P("zbask","the living room: his dad holds out his hand and asks for the phone, he hugs his phone against his chest, very red eyes",LR+[
  D(0.62,0,-0.45,[{"t":0,"pose":"give","mood":"neutral","voice":"dad","prop":"none"}],palm=True),H(-0.62,0,0.4,[{"t":0,"pose":"recoil","mood":"scared","prop":"smartphone"},{"t":"m0","pose":"think","mood":"confused","prop":"smartphone"}]),
  cam(0,0,1.45,5.4,via=[["m0",{"d":4.6}]])]),
P("zbknow","close on him sweating with the phone against his chest: he knows something",LR+[H(0,0,0.15,[{"t":0,"pose":"think","mood":"confused","glance":"right"},{"t":"m0","pose":"shiver","mood":"scared"}]),
  cam(0,0,1.45,3.8,to={"d":3.0},T=1.8,lin=True)]),
P("zbtabs","the phone up close: 87 tabs, he scrolls and there are always more",[["pocket_phone",0,0,0,{"y":1.45,"mode":"tabs","scroll":[[0,0],[2.6,1]]}],cam(0,0,1.45,3.4,to={"d":2.9},T=2.0,lin=True)],wall="#c88a58"),
P("zbfire","he throws his arms up and screams fire in the middle of the living room, his dad does not blink",LR+[H(-0.45,0.1,0.1,[{"t":0,"pose":"point","mood":"happy"},{"t":"m0-.15","pose":"scream","mood":"shock"}]),D(0.75,-0.15,-0.45,HAND,palm=True),
  cam(-0.05,0,1.4,5.4,via=[["m0",{"d":4.4}]])]),
P("zbmom","the garden: his mom runs out of the house hugging a giant TV with the cable dragging",[["party_house",0,-2.0,0,{"plain":True}],["arm_tv",-0.55,0.62,0.45,{"y":0.72,"s":0.66,"go":[1.0,0,0.5,1.5,0]}],
  A("mom",-0.75,0.15,0.6,[{"t":0,"pose":"run","mood":"scared","to":[0.25,0.65],"T":1.5}]),
  cam(0,0,1.35,6.4,to={"d":5.8},T=1.6,lin=True,depth=60)],OUT),
P("zbstill","his dad exactly the same, one eyebrow up, with his hand out",LR+[D(0,0,-0.15,[{"t":0,"pose":"give","mood":"bored","prop":"none"}],palm=True),cam(0,0,1.5,4.0,to={"d":3.1},T=1.8,lin=True)]),
P("zbfaint","he faints on the living room floor, nobody catches him, his dad looks from above with his hand out",LR+[H(-0.15,0.35,0.1,[{"t":0,"pose":"cover","mood":"shock"},{"t":0.5,"pose":"fall","mood":"sad"},{"t":1.2,"pose":"lie","mood":"happy"}]),D(1.0,-0.35,-0.5,HAND,palm=True),
  cam(0.1,0,1.1,5.8,via=[["m0",{"y":0.8,"d":5.0}]])]),
P("zbnice","he is lying on the rug with his hands on his belly, comfortable, above him the hand of his dad",[["shop_none",0,0,0,{}] if False else ["sofa",-2.0,-0.2,1.5708,{"c":"#5a8ad0","w":2.8}],H(0,0.2,0,[{"t":0,"pose":"lie","mood":"smug"}]),D(-0.7,-0.55,1.2,HAND,palm=True),
  cam(0,-0.1,1.0,5.4,ry=1.5708,pitch=0.1,to={"d":4.8},T=1.8,lin=True)]),
P("zbface","his dad holds the phone in front of his face, he makes a horrible face with his tongue out",LR+[D(0.68,0,-0.5,[{"t":0,"pose":"point","mood":"neutral","prop":"smartphone"}]),H(-0.45,0.05,0.35,[{"t":0,"pose":"stand","mood":"neutral"},{"t":"m0-.1","pose":"clench","mood":"disgust","take":"eyes_pop"}]),
  cam(0,0,1.45,4.9,via=[["m0",{"x":-0.25,"d":3.5}]])]),
P("zblock","the phone screen: a sad face scanner that says WHO IS THIS",[["pocket_phone",0,0,0,{"y":1.45,"mode":"lock"}],cam(0,0,1.45,3.3,to={"d":2.9},T=1.4,lin=True)],wall="#c88a58"),
P("zbproud","he raises his chin with the ugly face, very proud, his dad waits",LR+[H(-0.4,0.1,0.25,[{"t":0,"pose":"flex","mood":"smug"}]),D(0.75,-0.1,-0.5,[{"t":0,"pose":"cross_arms","mood":"bored","prop":"none"}]),cam(-0.05,0,1.45,4.4,to={"d":3.8},T=1.4,lin=True)]),
P("zbshake","extreme close-up of his face shaking, sweating, about to explode",LR+[H(0,0,0,[{"t":0,"pose":"clench","mood":"disgust"},{"t":"m0","pose":"shiver","mood":"scared"}],take="steam"),cam(0,0,1.5,3.0,to={"d":2.2},T=2.2,lin=True)]),
P("zbsneeze","he sneezes with his whole body, the phone in his dad's hand turns green",LR+[H(-0.4,0.1,0.35,[{"t":0,"pose":"stretch","mood":"shock"},{"t":"m0-.1","pose":"bow","mood":"cry"}]),D(0.7,0,-0.5,[{"t":0,"pose":"point","mood":"neutral","prop":"smartphone"}]),cam(0,0,1.4,4.6,to={"d":4.1},T=1.2,lin=True)]),
P("zbopen","the phone screen turns green: UNLOCKED",[["pocket_phone",0,0,0,{"y":1.45,"mode":"lock","open":0.12}],cam(0,0,1.45,3.1,to={"d":2.8},T=1.0,lin=True)],wall="#c88a58"),
P("zbfirst","his dad's thumb on the phone: 87 tabs, the first one says how to act normal",[["pocket_phone",0,0,0,{"y":1.45,"mode":"tabs","first":"how to act normal"}],cam(0,0,1.45,3.4,via=[["m0",{"y":1.72,"d":2.2}]])],wall="#c88a58"),
P("zbtype","the search bar: the thumb types one letter, w, and it suggests weather",[["pocket_phone",0,0,0,{"y":1.45,"mode":"type","typed":"w","tap":"m0","hint":"weather"}],cam(0,0,1.45,3.3,to={"d":2.8},T=2.0,lin=True)],wall="#c88a58"),
P("zbbreathe","he breathes out relieved with a hand on his chest, his dad looks at the phone",LR+[H(-0.45,0.1,0.15,[{"t":0,"pose":"stretch","mood":"happy"},{"t":0.8,"pose":"stand","mood":"happy"}]),D(0.7,-0.05,-0.35,[{"t":0,"pose":"write","mood":"neutral","prop":"smartphone"}]),cam(0,0,1.4,4.7,to={"d":4.2},T=1.4,lin=True)]),
P("zbweird","the search bar finishes alone: why is my dad so weird",[["pocket_phone",0,0,0,{"y":1.45,"mode":"type","typed":"w","tap":-1,"full":"why is my dad so weird","at":"m0-.1"}],cam(0,0,1.45,3.2,via=[["m0",{"y":1.5,"d":2.9}]])],wall="#c88a58"),
P("zbreads","his dad reads it twice and slowly raises his eyes to him",LR+[D(0.35,0,-0.3,[{"t":0,"pose":"write","mood":"neutral","prop":"smartphone"},{"t":"m0","pose":"stand","mood":"sad","prop":"smartphone","glance":"left"}]),H(-0.85,0.1,0.5,[{"t":0,"pose":"cover","mood":"scared"}]),
  cam(0.1,0,1.45,4.6,via=[["m0",{"x":0.3,"d":3.2}]])]),
P("zbown","his dad takes his own phone out of his pocket: he now has two, he opens his mouth",LR+[D(0.6,0,-0.3,[{"t":0,"pose":"grab","mood":"smug","prop":"none"},{"t":0.6,"pose":"write","mood":"smug","prop":"smartphone"}]),H(-0.6,0.05,0.35,[{"t":0,"pose":"stand","mood":"confused"},{"t":0.8,"pose":"recoil","mood":"shock"}]),
  cam(0,0,1.4,4.9,to={"d":4.3},T=2.0,lin=True)]),
P("zbson","his dad's search bar: he types w and it finishes: why is my son",[["pocket_phone",0,0,0,{"y":1.45,"mode":"type","typed":"w","tap":0.5,"full":"why is my son so weird","at":"m0-.1","skin":"#e8b088"}],cam(0,0,1.45,3.3,via=[["m0",{"y":1.5,"d":2.9}]])],wall="#a87a68"),
]
places(pl)
ST=dict(state="stoned")
c2=lambda **k:[M(**ST),M("dad",0.8,**dict({"pose":"stand"},**k))]
sc=[
S(1,"Your dad wants your phone. He says, just real quick, and you're so cooked on zaza.",[
  B("Your dad","zbask",c2(pose="give"),head="87 TABS OPEN",hi="DAD WANTS YOUR PHONE",marks=["and"])],says=[{"who":"dad","text":"just real quick,"}]),
S(10,"Nobody borrows a phone real quick. He knows something.",[B("Nobody","zbknow",[M(pose="think",mood="scared",**ST)],marks=["knows"])]),
S(2,"You have eighty-seven tabs open, and you don't remember any of them. So you do the normal thing. You scream, fire!",[
  B("You have","zbtabs",[M(**ST)],marks=["remember"]),B("So you","zbfire",[M(pose="scream",mood="shock",**ST),M("dad",0.8)],marks=["scream"])]),
S(3,"Your mom runs out with the TV. She doesn't even ask about you. Your dad doesn't move. His hand is still out.",[
  B("Your mom","zbmom",[M(**ST),M("mom",0.8,pose="run",mood="scared")],marks=["even"]),B("Your dad doesn't","zbstill",c2(pose="give"),marks=["hand"],hit=True)]),
S(4,"So you faint. Nobody catches you. You stay down there. It's kind of nice. His hand is still out.",[
  B("So you","zbfaint",[M(pose="fall",**ST),M("dad",0.8)],marks=["Nobody"],snd=[["thud",1.1,0.7]]),B("You stay","zbnice",[M(pose="lie",mood="happy",**ST),M("dad",0.8)],marks=["nice","hand"])]),
S(5,"Fine. You hand it over. It wants your face. So you make a different face. Still locked. You've never been so ^damn proud.",[
  B("Fine","zbface",c2(),marks=["face","different"]),B("Still","zblock",[M(**ST)],hit=True),B("You've","zbproud",[M(pose="flex",mood="smug",**ST),M("dad",0.8,pose="stand")])],figurative=["hand it over"]),
S(6,"Eleven seconds. Your face starts to shake. Then you sneeze. Unlocked.",[
  B("Eleven","zbshake",[M(pose="shiver",mood="scared",**ST)],marks=["shake"]),B("Then you","zbsneeze",[M(pose="bow",**ST),M("dad",0.8)],marks=["sneeze"]),B("Unlocked","zbopen",[M(**ST)],hit=True,snd=[["ding",0.12,0.7]])]),
S(7,"He opens the browser. The first tab says, how to act normal. He types one letter. W. For weather. You can breathe again.",[
  B("He opens","zbfirst",[M(**ST)],marks=["first"]),B("He types","zbtype",[M(**ST)],marks=["W"]),B("You can","zbbreathe",[M(pose="stretch",mood="happy",**ST),M("dad",0.8)])],figurative=["opens the browser"]),
S(8,"Then your phone finishes it for him. Why is my dad so weird. He reads it. Twice. Then he looks at you for a very long time.",[
  B("Then your","zbweird",[M(**ST)],marks=["Why"]),B("He reads","zbreads",[M(pose="cover",mood="scared",**ST),M("dad",0.8)],marks=["looks","long"],snd=[["crickets",1.6,0.6]])]),
S(9,"And he takes out his own phone. It was in his pocket the whole ^fucking time. He types one letter. Why is my son...",[
  B("And he","zbown",c2(pose="phone"),marks=["It"]),B("He types","zbson",[M(**ST)],marks=["Why"])]),
]
for i,x in enumerate(sc): x["id"]="s%d"%(i+1)
EP("2026-12-31-dad-real-quick-01-en","What If Your Dad Borrowed Your Phone And You Had 87 Tabs Open?",sc,exp={"cast":"crowd"},
   experiment="réplica del vídeo del padre que pide el móvil (Luis, 30-12)",comment_hook="¿Cuál es la primera pestaña que vería tu padre?")
