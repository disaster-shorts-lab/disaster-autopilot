from lib2 import *
IN={"indoor":True,"dress":False,"windows":False,"walls":False,"wall":"#f0b8a4","floor":"#b8845a"}
OUT={"indoor":False,"dress":False,"life":False,"ground":"#7cc95a","floor":"#7cc95a","sky":["#4fa8ee","#cfeaff"],"horizon":"#cfeaff","walls":False,"fore":False}
def P(name,desc,props,base=IN,**kw):
    d=dict(base); d.update(kw); d.update({"name":name,"desc":desc,"props":props}); return d
def H(x,z,ry,seq,**kw): return A("hero",x,z,ry,seq,**kw)
WD={"top":"#ffffff","bottom":"#ffffff"}
def G(x,z,ry,seq,white=False,**kw): return A("girlfriend",x,z,ry,seq,**(dict(dress=WD) if white else {}),**kw)
ART=["wall_art",0,-3.02,0,{"items":[["frame",-0.85,2.5,0.9,0.75,0,{"of":"boat","c":"#8a5a34"}],["frame",0.85,2.5,0.9,0.75,0,{"of":"boat","c":"#8a5a34"}]]}]
SF=[["sofa",0,-0.55,0,{"c":"#fff0d8","w":2.6}],ART,["plant",1.85,-1.6,0,{}]]
PO=["ring_porch",0,0,0,{}]
pl=[
P("zccouch","the couch: she eats a cookie and he, next to her, talks on the phone with a very serious face",SF+[
  G(-0.55,-0.4,0.15,[{"t":0,"pose":"eat","mood":"happy","prop":"cookie","seat":True},{"t":"m0","pose":"stand","mood":"shock","seat":True,"glance":"right"}]),H(0.55,-0.4,-0.1,[{"t":0,"pose":"phone","mood":"neutral","seat":True,"voice":"main"}]),
  cam(0,-0.2,1.3,5.0,via=[["m0",{"d":4.3}]])]),
P("zcchew","close on her: she stops chewing with the cookie in the air",SF+[G(0,-0.4,0.1,[{"t":0,"pose":"stand","mood":"shock","seat":True,"prop":"cookie","glance":"right"}]),cam(0,-0.3,1.35,3.4,to={"d":2.7},T=1.2,lin=True)]),
P("zcdad","her dad on the phone at home with a tool belt",[["wall_art",0,-3.02,0,{"items":[["poster",0,2.6,1.4,0.6,0,{"t":"BEST DAD","head":"#2f7a54"}]]}],["plant",-1.6,-1.8,0,{}],A("dad",0,0,-0.1,[{"t":0,"pose":"phone","mood":"happy","voice":"dad"}]),cam(0,0,1.45,4.2,to={"d":3.6},T=1.3,lin=True)],wall="#a8c8c0"),
P("zcyou","close on him on the couch with the phone: very sure of himself",SF+[H(0,-0.4,0,[{"t":0,"pose":"phone","mood":"smug","seat":True,"voice":"main"}]),cam(0,-0.3,1.35,3.8,to={"d":3.2},T=1.6,lin=True)]),
P("zcfine","she shrugs with the cookie: she wanted something more romantic",SF+[G(-0.2,-0.4,0,[{"t":0,"pose":"think","mood":"confused","seat":True},{"t":"m0","pose":"shrug","mood":"happy","seat":True}]),cam(-0.1,-0.3,1.35,3.8,to={"d":3.2},T=1.6,lin=True)]),
P("zccall","she whispers into the phone with a hand on her mouth, excited",[ART,["plant",-1.6,-1.8,0,{}],G(0,0,0,[{"t":0,"pose":"phone","mood":"love"}]),cam(0,0,1.4,3.9,to={"d":3.2},T=1.4,lin=True)]),
P("zcmom","her mom on the phone, one hand up swearing",[["wall_art",0,-3.02,0,{"items":[["frame",0,2.5,0.9,0.75,0,{"of":"boat","c":"#8a5a34"}]]}],["plant",1.6,-1.8,0,{}],A("mom",0,0,0,[{"t":0,"pose":"raise_hand","mood":"happy","prop":"none"}]),cam(0,0,1.4,4.0,to={"d":3.4},T=1.0,lin=True)],wall="#c8b0d8"),
P("zctext","her phone up close: a message from AUNT LINDA that says I know nothing",[["chat_phone",0,0,0,{"y":1.45,"title":"AUNT LINDA","msgs":[{"s":["I KNOW","NOTHING"],"t":"m0-.1"}]}],cam(0,0,1.45,4.3,to={"d":3.9},T=2.0,lin=True)],wall="#5a4a7a"),
P("zcnails","a nail salon full of colored bottles: she puts her hands on the pink table, the nail lady works",[["nail_bar",0,0,0,{}],G(-0.5,-0.3,0.25,[{"t":0,"pose":"give","mood":"happy"}],palm=True),A("tanya",0.55,-0.3,-0.3,[{"t":0,"pose":"write","mood":"happy","voice":"cashier"}]),cam(0,0,1.45,5.2,via=[["m0",{"d":4.4}]])],wall="#ffd0e0",floor="#f4e4e8"),
P("zcoval","close on her at the nail table: dreamy, two fingers up",[["nail_bar",0,0,0,{}],G(0,-0.3,0,[{"t":0,"pose":"point","mood":"love"}]),cam(0,-0.1,1.45,3.8,to={"d":3.2},T=1.4,lin=True)],wall="#ffd0e0",floor="#f4e4e8"),
P("zchoney","close on the nail lady: she looks at her over the table, very slowly",[["nail_bar",0,0,0,{}],A("tanya",0,-0.3,0,[{"t":0,"pose":"cross_arms","mood":"bored","voice":"cashier"}]),cam(0,-0.1,1.45,3.6,to={"d":3.0},T=1.6,lin=True)],wall="#ffd0e0",floor="#f4e4e8"),
P("zcdress","she comes out in a white dress and spins, a mailbox next to her",[["party_house",0,-1.6,0,{"plain":True}],["mailbox",0.95,0.2,-0.2,{}],G(-0.35,0,0.1,[{"t":0,"pose":"spin","mood":"love"},{"t":"m0","pose":"grab","mood":"smug"}],white=True),cam(0.15,0,1.3,5.4,via=[["m0",{"d":4.5}]],depth=60)],OUT),
P("zcshout","the porch from outside: he calls with a hand next to his mouth, a drill in the other hand",[PO,["ring_box",0.75,0.35,-0.2,{"y":0.03}],H(-0.1,0.1,0.1,[{"t":0,"pose":"wave","mood":"happy","voice":"main"}]),cam(0.1,0,1.3,4.8,to={"d":4.2},T=1.8,lin=True,depth=60)],OUT),
P("zcknee","the porch: he is down on one knee in front of her, a little box next to him, she covers her mouth",[PO,["ring_box",0.15,0.65,0,{"y":0.03,"s":0.8}],H(0.62,0.35,-0.6,[{"t":0,"pose":"kneel","mood":"happy"}]),G(-0.6,-0.35,0.5,[{"t":0,"pose":"recoil","mood":"shock"},{"t":"m1","pose":"cover","mood":"cry"}],white=True),cam(0,0,1.2,5.4,via=[["m0",{"d":5.0}],["m1",{"x":-0.1,"y":1.3,"d":4.5}]],depth=60)],OUT),
P("zccry","close on her crying of happiness with her hands together",[PO,G(0,0,0,[{"t":0,"pose":"plead","mood":"cry"}],white=True),cam(0,0,1.45,3.6,to={"d":2.8},T=1.6,lin=True,depth=60)],OUT),
P("zcmarch","close on him on his knee: he does not understand anything",[PO,H(0,0.2,0,[{"t":0,"pose":"kneel","mood":"confused","voice":"main"}]),cam(0,0,1.2,4.0,to={"d":3.3},T=1.6,lin=True,depth=60)],OUT),
P("zchand","he holds out his hand, she gives him her left hand looking away, very elegant",[PO,H(0.55,0.2,-0.6,[{"t":0,"pose":"give","mood":"neutral"}],palm=True),G(-0.5,0.0,0.5,[{"t":0,"pose":"give","mood":"smug","glance":"left"}],palm=True,white=True),cam(0,0,1.3,4.6,to={"d":4.0},T=1.6,lin=True,depth=60)],OUT),
P("zcscrews","her open palm up close: two screws fall on it",[PO,["open_hand",0,0.6,0,{"y":1.45,"s":0.95,"rz":0.05,"screws":"m0-.1"}],cam(0,0.6,1.5,3.4,to={"d":2.9},T=1.8,lin=True,depth=60)],OUT),
P("zcbox","the little box up close: it says RING! smart doorbell",[PO,["ring_box",0,0.6,0,{"y":0.8,"s":2.4}],cam(0,0.6,1.32,3.6,via=[["m0-.1",{"d":2.5}]],depth=60)],OUT),
P("zclook","close on her with the two screws in her hand: her smile falls down",[PO,G(0,0,0,[{"t":0,"pose":"stand","mood":"love"},{"t":0.5,"pose":"stand","mood":"shock"}],white=True),cam(0,0,1.45,3.2,to={"d":2.6},T=1.2,lin=True,depth=60)],OUT),
P("zcrec","the doorbell camera recording: she on the porch with the phone on speaker, he behind with the instructions",[["party_house",0,-6,0,{"plain":True}],["rec_frame",0,1.7,0,{"y":1.36,"w":1.35,"h":2.5}],
  G(-0.2,0.2,0.1,[{"t":0,"pose":"phone","mood":"sad"}],white=True),H(0.75,-0.7,-0.2,[{"t":0,"pose":"write","mood":"happy"}]),cam(0,0,1.36,5.2,depth=60)],OUT),
P("zcscream","her mom at home screams at the phone jumping on the couch",[["sofa",0,-0.9,0,{"c":"#a87ac8","w":2.4}],A("mom",0,0,0,[{"t":0,"pose":"scream","mood":"happy","voice":"mom"}]),cam(0,0,1.4,4.2,to={"d":3.4},T=1.4,lin=True)],wall="#c8b0d8"),
P("zcend","the doorbell camera recording: she looks straight at the camera in her little white dress, he smiles behind with a thumb up",[["party_house",0,-6,0,{"plain":True}],["rec_frame",0,1.4,0,{"y":1.42,"w":1.35,"h":2.5}],
  G(-0.1,0.1,0,[{"t":0,"pose":"phone","mood":"sad","glance":"cam"}],white=True),H(0.62,-0.75,-0.1,[{"t":0,"pose":"thumbs_up","mood":"happy"}]),cam(0,0,1.42,4.9,depth=60)],OUT),
]
places(pl)
g=lambda **k: M("girlfriend",0.3,**dict({"pose":"stand"},**k))
def T(i,n,b,**k): return S(i,n,b,speaker="girlfriend",**k)
sc=[
T(1,"My boyfriend is on the phone with my dad. He says, I got the ring. I'm doing it Saturday.",[B("My boyfriend","zccouch",[M(pose="phone"),g(pose="recoil",mood="shock")],head="I GOT THE RING",hi="I'M DOING IT SATURDAY",marks=["He","ring"])],says=[{"who":"main","text":"I got the ring. I'm doing it Saturday."}]),
T(2,"I stop chewing. My dad says, you need any help? Nah, I watched a guy do it on YouTube.",[B("I stop","zcchew",[M(),g(pose="eat")]),B("My dad","zcdad",[M(),M("dad",0.8,pose="phone")]),B("Nah","zcyou",[M(pose="phone",mood="smug"),g()])],says=[{"who":"dad","text":"you need any help?"},{"who":"main","text":"Nah, I watched a guy do it on YouTube."}]),
T(3,"On YouTube? I wanted something more romantic. But fine.",[B("On YouTube","zcfine",[g(pose="shrug")],marks=["romantic","But"])]),
T(4,"I call my mom. Don't tell anybody. She swears. Eleven minutes later, my aunt in Ohio texts me. I know nothing.",[B("I call","zccall",[g(pose="phone")],marks=["tell"]),B("She swears","zcmom",[M(),M("mom",0.8,pose="salute")]),B("Eleven","zctext",[g()],marks=["nothing"],snd=[["ding",1.9,0.6]])]),
T(5,"Friday, I spend ninety dollars on my nails. The lady asks, what shape? I say, oval. Maybe two carats. Honey, I mean your nails.",[
  B("Friday","zcnails",[M(),M("cashier",0.8,pose="write")],marks=["The"]),B("I say","zcoval",[g(pose="point",mood="love")],marks=["Maybe"]),B("Honey","zchoney",[M(),M("cashier",0.8,mood="bored")],hit=True)],says=[{"who":"cashier","text":"what shape?"},{"who":"cashier","text":"Honey, I mean your nails."}],figurative=["asks me"]),
T(6,"Saturday morning, I put on a little white dress. To check the ^fucking mail.",[B("Saturday","zcdress",[g(pose="spin",mood="love")],marks=["To"])]),
T(7,"Then he yells from outside. Babe, can you come here? I need a hand.",[B("Then he","zcshout",[M(pose="scream"),g()],marks=["Babe","hand"])],says=[{"who":"main","text":"Babe, can you come here? I need a hand."}]),
T(8,"I open the door. He's down on one knee. There's a little box next to him. I start crying. I waited four years for this!",[B("I open","zcknee",[M(pose="kneel"),g(pose="cover",mood="cry")],marks=["knee","box"],shows="proposal"),B("I start","zccry",[g(pose="plead",mood="cry")],marks=["waited"])],seen={"box":"ring_box","door":"ring_porch"}),
T(9,"He looks confused. Babe, we moved in in March.",[B("He looks","zcmarch",[M(pose="shrug",mood="confused"),g()],marks=["Babe"])],says=[{"who":"main","text":"Babe, we moved in in March."}]),
T(10,"He reaches for my hand. I give him the left one. And he puts two screws in it.",[B("He reaches","zchand",[M(pose="give"),g(pose="give",mood="love")],marks=["left"]),B("And he","zcscrews",[M(),g()],marks=["screws"],snd=[["clink",1.0,0.7]])]),
T(11,"I look at the box. And yes. It says ring.",[B("I look","zclook",[g(mood="shock")]),B("And yes","zcbox",[M(),g()],marks=["ring"])],seen={"box":"ring_box"}),
T(12,"Ten minutes later, my mom calls. And the first video our new camera ever records is this. How many carats?!",[B("Ten","zcrec",[M(),g(pose="phone")],marks=["first"]),B("How","zcscream",[M(),M("mom",0.8,pose="scream",mood="happy")],hit=True)],says=[{"who":"mom","text":"How many carats?!"}]),
T(13,"And me, in my little white dress. Mom. It's a ^fucking doorbell.",[B("And me","zcend",[M(pose="thumbs_up"),g(pose="phone",mood="sad")],marks=["Mom","It's"])]),
]
EP("2027-01-03-got-the-ring-01-en","What If He Told Your Dad He Got The Ring?",sc,exp={"cast":"crowd"},
   experiment="réplica del vídeo del anillo que era un timbre (Luis, 30-12)",comment_hook="¿Cuántos quilates? Etiqueta a quien ya habría llamado a su madre")
