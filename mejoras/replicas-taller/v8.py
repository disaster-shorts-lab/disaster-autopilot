from lib2 import *
ROOM={"indoor":True,"dress":False,"windows":False,"walls":False}
IN={"indoor":False,"dress":False,"life":False,"ground":"#e8d8c4","floor":"#e8d8c4","sky":["#bfe8fa","#e8f6fc"],"horizon":"#e8f6fc","walls":False,"fore":False}
DK=dict(IN,ground="#141a30",floor="#141a30",sky=["#0c1024","#141a38"],horizon="#141a38")
HM=dict(ROOM,floor="#b8845a",wall="#8ab0a8")
def P(name,desc,props,base=IN,**kw):
    d=dict(base); d.update(kw); d.update({"name":name,"desc":desc,"props":props}); return d
def H(x,z,ry,seq,g=False,**kw): kw.setdefault("state","stoned"); return A("hero",x,z,ry,seq,**(dict(costume="granny",hat="none") if g else {}),**kw)
def F(x,z,ry,seq,p=False,**kw):
    sit=any(q.get("seat") for q in seq) and kw.get("legs",True)
    kw.setdefault("state","stoned")
    for q in seq: q.setdefault("prop","none")
    return A("gary",x,z,ry,seq,**(dict(costume="princess_sit" if sit else "princess") if p else {}),**kw)
ML=lambda i=0,**k: ["mall_hall",0,0,0,dict({"i":i},**k)]
def ppl(*xs): return [["figure",x,z,ry,{"act":a} if a else {}] for x,z,ry,a in xs]
LR=[["sofa",0,-0.8,0,{"c":"#d86a4a","w":2.6}],["wall_art",0,-3.02,0,{"items":[["frame",-0.9,2.5,0.9,0.75,0,{"of":"boat","c":"#8a5a34"}],["frame",0.9,2.5,0.9,0.75,0,{"of":"boat","c":"#8a5a34"}]]}],["plant",1.9,-1.8,0,{}]]
pl=[
P("zdmall","the mall: his friend whispers without moving a finger, both with red eyes, a map stand next to them",[ML(0,nosign=True),A("tanya",-1.5,-1.9,0.6,[{"t":0,"pose":"drink","mood":"happy"}]),A("jay",0.2,-2.0,-0.3,[{"t":0,"pose":"write","mood":"bored","prop":"smartphone"}]),["mall_map",1.25,-0.75,-0.3,{"at":[-0.4,0.1]}],
  H(-0.6,0.0,0.25,[{"t":0,"pose":"recoil","mood":"scared"},{"t":"m1","pose":"stand","mood":"scared"}]),F(0.35,0.1,-0.25,[{"t":0,"pose":"cover","mood":"scared"},{"t":"m0","pose":"point","mood":"shock","voice":"secondary"}]),
  cam(0,0,1.35,6.0,via=[["m1",{"d":4.9}]])]),
P("zdmap","the map up close: a red dot beating, YOU ARE HERE",[ML(0),["mall_map",0,0.4,0,{"at":[-0.3,0.15]}],cam(0,0.4,1.3,4.2,via=[["m0",{"x":-0.1,"y":1.3,"d":2.9}]])]),
P("zdhow","close on him: his eyes open wide",[ML(1),H(0,0,0,[{"t":0,"pose":"facepalm","mood":"shock"},{"t":0.35,"pose":"scream","mood":"shock"}]),cam(0,0,1.5,3.8,to={"d":3.0},T=1.3,lin=True)]),
P("zdrun","both run across the mall with their arms up, people look at them",[ML(2),*ppl((-1.9,-1.4,0.5,"drink"),(2.0,-1.5,-0.5,"")),
  H(-0.9,-0.3,0.2,[{"t":0,"pose":"run","mood":"scared","to":[0.6,1.1],"T":1.8}]),F(-2.1,-0.1,0.5,[{"t":0,"pose":"run","mood":"scared","to":[-0.35,0.2],"T":1.8}]),cam(0,0,1.35,6.0,to={"d":5.4},T=1.8,lin=True)]),
P("zdglass","both hide behind a glass door, stuck to the glass, completely visible; the door opens by itself",[ML(3),["glass_doors",0,0.55,0,{"at":"m0"}],
  H(-0.5,0,0.1,[{"t":0,"pose":"hide","mood":"scared"},{"t":"m0+.3","pose":"stand","mood":"shock"}]),F(0.55,0,-0.1,[{"t":0,"pose":"hide","mood":"scared"},{"t":"m0+.4","pose":"cover","mood":"scared"}]),
  cam(0,0.3,1.3,5.8,to={"d":5.2},T=2.2,lin=True)]),
P("zddot","another map: the red dot moves from one side to the other",[ML(4),["mall_map",0,0.4,0,{"from":[-0.75,0.5],"at":[0.55,-0.5],"move":"m0"}],cam(0,0.4,1.25,4.0,via=[["m0",{"d":3.3}]])]),
P("zdmoved","close on his friend: he looks at both sides, sweating",[ML(5),F(0,0,0,[{"t":0,"pose":"panic","mood":"shock","voice":"secondary"}]),cam(0,0,1.45,3.8,to={"d":3.1},T=1.3,lin=True)]),
P("zdblend","a costume stand with a red curtain and light bulbs: his friend pushes him in",[ML(1,plants=False),["costume_stand",0,-0.4,0,{}],H(-0.4,0.3,0.2,[{"t":0,"pose":"recoil","mood":"confused"}]),F(0.6,0.25,-0.4,[{"t":0,"pose":"give","mood":"smug","voice":"secondary"}]),cam(0,0,1.5,5.6,to={"d":5.0},T=1.6,lin=True)]),
P("zdcost","the red curtain: he comes out dressed as a grandma with glasses and pearls, his friend as a pink princess with a crown",[ML(1,plants=False),["costume_stand",0,-0.4,0,{}],H(-0.62,0.35,0.15,[{"t":0,"pose":"shrug","mood":"confused"}],g=True),F(0.62,0.35,-0.1,[{"t":0,"pose":"spin","mood":"love"},{"t":"m0","pose":"flex","mood":"smug"}],p=True),cam(0,0,1.4,5.0,to={"d":4.4},T=2.0,lin=True)]),
P("zdwhy","close on the grandma: he looks at his friend from top to bottom",[ML(2),H(0,0,0.25,[{"t":0,"pose":"cross_arms","mood":"disgust","glance":"right"}],g=True),cam(0,0,1.5,3.8,to={"d":3.3},T=1.4,lin=True)]),
P("zddudes","close on the princess: very serious, a finger up",[ML(3),F(0,0,-0.1,[{"t":0,"pose":"point","mood":"smug","voice":"secondary"}],p=True),cam(0,0,1.45,3.9,to={"d":3.3},T=1.6,lin=True)]),
P("zdtv","the store camera screen hanging from the ceiling: a grandma and a princess looking up on it",[ML(4),["shop_tv",0,1.35,0,{"y":1.5,"w":1.62,"h":2.15}],H(-0.5,0.0,0.15,[{"t":0,"pose":"wave","mood":"confused"}],g=True),F(0.52,0.0,-0.15,[{"t":0,"pose":"recoil","mood":"shock"}],p=True),cam(0,0.3,1.45,5.2,via=[["m0",{"d":4.4}]])]),
P("zdgood","close on the princess: he takes a breath, impressed",[ML(5),F(0,0,0,[{"t":0,"pose":"think","mood":"scared","voice":"secondary"}],p=True),cam(0,0,1.45,3.5,to={"d":3.0},T=1.0,lin=True)]),
P("zdsplit","both run to opposite sides, a grandma and a princess",[ML(0),H(-0.4,0.2,-1.0,[{"t":0,"pose":"run","mood":"scared","to":[-1.35,0.3],"T":2.2}],g=True),F(0.4,0.2,1.0,[{"t":0,"pose":"run","mood":"scared","to":[1.35,0.3],"T":2.2}],p=True),cam(0,0,1.35,6.4)]),
P("zdlaser","a secret dark hallway with red lasers and a vault: the grandma sneaks under them",[["spy_hall",0,0,0,{"door":1}],["laser_net",0,-0.2,0,{"n":11,"w":2.4}],H(-0.9,0.1,0.5,[{"t":0,"pose":"sneak","mood":"smug","to":[0.5,0.3],"T":2.0}],g=True),cam(0,0,1.35,5.2,to={"d":4.7},T=2.0,lin=True)],DK),
P("zdpad","the top secret keypad glows blue: B and 7 light up",[["spy_hall",0,-1.5,0,{}],["chip_machine",0,0,0,{"spy":1,"at":0.5}],cam(0.3,0,1.95,4.2,via=[["m0",{"x":0.7,"y":2.1,"d":2.4}]])],DK),
P("zdin","close on the grandma, blue light on the face: I'm in",[["spy_hall",0,0,0,{"door":1}],["laser_net",0,-1.6,0,{"n":9,"w":2.2}],H(0,0,0,[{"t":0,"pose":"phone","mood":"smug","prop":"none"}],g=True),cam(0,0,1.5,3.4,to={"d":2.8},T=0.9,lin=True)],DK),
P("zdstuck","the snack machine in the food court: the B7 bag leans and gets stuck, the grandma against the glass",[ML(3,plants=False),["chip_machine",0.35,-0.4,0,{"at":-2,"stuck":0.5}],H(-0.95,0.35,0.9,[{"t":0,"pose":"point","mood":"happy"},{"t":0.7,"pose":"facepalm","mood":"sad"}],g=True),cam(-0.2,0,1.6,5.6,to={"d":5.0},T=1.6,lin=True)]),
P("zdcall","the princess on the phone, hiding behind a plant, terrified",[ML(5),["plant",0.7,0.55,0,{}],F(0,0,0,[{"t":0,"pose":"phone","mood":"scared","voice":"secondary"}],p=True),cam(0.1,0,1.4,4.4,to={"d":3.7},T=1.6,lin=True)]),
P("zdmicro","the ice cream bar: the grandma hides behind a microwave on the counter, half her head out",[["melty_bar",0,0,0,{"mx":0.1}],H(-0.42,-0.55,0.1,[{"t":0,"pose":"hide","mood":"scared"}],g=True,y=0.42,legs=False),cam(0,0,1.5,4.8,to={"d":4.0},T=1.5,lin=True)]),
P("zdbullet","slow motion: something small flies past his nose with rings of air",[["melty_bar",0,-0.6,0,{"micro":False}],["slow_pop",0,1.0,0,{"y":1.62,"T":2.4,"from":-1.2,"to":1.3,"s":0.8}],H(0,0.4,0,[{"t":0,"pose":"recoil","mood":"shock"}],g=True),cam(0,0.4,1.6,3.6,to={"d":2.9},T=2.2,lin=True)]),
P("zdbutter","close on the grandma with popcorn on the nose, sniffing",[["melty_bar",0,-0.6,0,{"micro":False}],H(0,0.4,0,[{"t":0,"pose":"think","mood":"confused"}],g=True),cam(0,0.4,1.55,3.3,to={"d":2.9},T=1.2,lin=True)]),
P("zdpop","a guy makes popcorn, popcorn flying everywhere, looking at him",[ML(2,plants=False),["popcorn_oven",0.75,-0.5,-0.2,{}],A("marcus",-0.35,0,0.1,[{"t":0,"pose":"eat","mood":"confused","prop":"popcorn"}]),cam(0.15,0,1.35,4.8,to={"d":4.2},T=1.4,lin=True)]),
P("zdgetin","the princess drives a bullet train and holds out his hand: get in",[["bullet_train",0,0,0,{}],F(0.1,0,0,[{"t":0,"pose":"scream","mood":"angry","voice":"secondary"}],p=True,y=0.35,legs=False),cam(0,0,1.7,5.4,to={"d":4.8},T=1.2,lin=True)],DK),
P("zdhundred","a neon tunnel at full speed: both in the bullet train screaming",[["bullet_train",0,0,0,{}],H(-0.55,0,0.1,[{"t":0,"pose":"cheer","mood":"shock"}],g=True,y=0.35,legs=False),F(0.55,0,-0.1,[{"t":0,"pose":"scream","mood":"shock"}],p=True,y=0.35,legs=False),cam(0,0,1.7,5.6,to={"d":4.9},T=1.8,lin=True)],DK),
P("zdkid","the real mall: they sit in a tiny kids train that goes very slowly, a mall cop walks next to them eating",[ML(4,plants=False),["kid_train",-0.35,0.7,0.45,{}],
  F(-0.68,0.02,0.45,[{"t":0,"pose":"give","mood":"scared","seat":True}],p=True,y=0.28,legs=False),H(-1.1,-0.9,0.45,[{"t":0,"pose":"stand","mood":"shock","seat":True,"glance":"right"}],g=True,y=0.28,legs=False),A("cop",0.95,0.0,0.1,[{"t":0,"pose":"walk","mood":"bored"}]),
  cam(0,0,1.25,5.6,via=[["m0",{"d":4.8}]])]),
P("zddriver","outside the mall the princess points at a black car that arrives, its doors go up like wings",[["party_house",0,-9,0,{"plain":True}],["wing_car",0.95,-2.2,-0.25,{"from":7,"at":"m0"}],F(-0.15,0.35,0.35,[{"t":0,"pose":"point","mood":"smug","voice":"secondary"}],p=True),H(-0.95,0.2,0.4,[{"t":0,"pose":"clap","mood":"happy"}],g=True),cam(0,0,1.35,6.0,to={"d":5.5},T=1.8,lin=True,depth=60)],
  {"indoor":False,"dress":False,"life":False,"ground":"#6a6e7a","floor":"#6a6e7a","sky":["#ff9a6a","#ffdcb0"],"horizon":"#ffdcb0","walls":False,"fore":False}),
P("zdmom","the front of the black car: his mom drives with sunglasses and a headset, the princess next to her",[["car_face",0,0,0,{"c":0x2a2d38}],A("mom",0.42,-0.75,0,[{"t":0,"pose":"stand","mood":"neutral","voice":"mom"}],y=0.32,legs=False),F(-0.42,-0.75,0,[{"t":0,"pose":"stand","mood":"happy"},{"t":"m0","pose":"salute","mood":"scared"}],p=True,y=0.1,legs=False),cam(0,-0.4,1.45,4.6,to={"d":3.9},T=2.4,lin=True,depth=60)],
  {"indoor":False,"dress":False,"life":False,"ground":"#6a6e7a","floor":"#6a6e7a","sky":["#ff9a6a","#ffdcb0"],"horizon":"#ffdcb0","walls":False,"fore":False}),
P("zdmomq","close on the grandma in the back seat: his jaw falls",[["sofa",0,-0.75,0,{"c":"#3a3f4c","w":2.8}],H(0,-0.35,0,[{"t":0,"pose":"recoil","mood":"shock","seat":True}],g=True),cam(0,-0.2,1.4,3.2,to={"d":2.6},T=0.9,lin=True)],ROOM,wall="#5a5f70",floor="#3a3f4c"),
P("zdhome","home: both fall on the couch relieved, still in costume",LR+[H(-0.6,-0.6,0.1,[{"t":0,"pose":"sit","mood":"happy"}],g=True),F(0.6,-0.6,-0.1,[{"t":0,"pose":"sit","mood":"happy"}],p=True),cam(0,-0.3,1.35,4.9,to={"d":4.3},T=1.8,lin=True)],HM),
P("zdphone","his phone up close: HOW WAS YOUR VISIT TO THE MALL",[["chat_phone",0,0,0,{"y":1.45,"title":"THE MALL","msgs":[{"s":["HOW WAS YOUR","VISIT TODAY?"],"t":"m0-.1"}]}],cam(0,0,1.45,4.4,to={"d":4.0},T=2.0,lin=True)],ROOM,wall="#5a4a7a",floor="#b8845a"),
P("zdend","both on the couch look at the phone; the princess turns slowly to him",LR+[["mall_map",0.0,-2.2,0,{"y":0.75,"at":[0.1,0.35]}],H(-0.6,-0.6,0.2,[{"t":0,"pose":"write","mood":"scared","prop":"smartphone","seat":True}],g=True),F(0.6,-0.6,-0.3,[{"t":0,"pose":"cover","mood":"scared","seat":True},{"t":"m0","pose":"point","mood":"angry","seat":True,"voice":"secondary"}],p=True),cam(0,-0.3,1.4,4.6,to={"d":3.6},T=2.6,lin=True)],HM),
]
places(pl)
G=lambda **k: M("secondary",0.8,**k)
sc=[
S(1,"You and Gary are way too high at the mall. Don't move. They know we're here.",[B("You and","zdmall",[M(pose="recoil",mood="scared"),G(pose="point",mood="scared")],head="SOMEBODY IS",hi="FOLLOWING US",marks=["Don't","know"])],says=[{"who":"secondary","text":"Don't move. They know we're here."}]),
S(2,"Gary. It's a map. It says, you are here. How the ^fuck do they know that?!",[B("Gary","zdmap",marks=["you"]),B("How","zdhow",[M(pose="scream",mood="shock")],hit=True)]),
S(3,"So you run through three stores, and hide behind a glass door. It opens. It's automatic.",[B("So you","zdrun",[M(pose="run",mood="scared"),G(pose="run",mood="scared")]),B("and hide","zdglass",[M(pose="hide"),G(pose="hide")],marks=["opens"],snd=[["whoosh",2.0,0.5]])],seen={"door":"glass_doors"}),
S(4,"On the other side of the mall, there's another map. Bro. The ^fucking dot moved.",[B("On the","zddot",marks=["another"]),B("Bro","zdmoved",[M(),G(pose="panic",mood="shock")],hit=True)],says=[{"who":"secondary","text":"Bro. The ^fucking dot moved."}]),
S(5,"We gotta blend in. Two minutes later, you're somebody's grandma, and Gary is a princess.",[B("We gotta","zdblend",[M(),G(pose="give")]),B("Two","zdcost",[M(pose="shrug"),G(pose="flex")],marks=["Gary"])],says=[{"who":"secondary","text":"We gotta blend in."}]),
S(6,"Why the ^fuck are you a princess? Bro, they're looking for two dudes. Fair enough.",[B("Why","zdwhy"),B("Bro","zddudes",[M(),G(pose="point")],marks=["Fair"])],says=[{"who":"secondary","text":"Bro, they're looking for two dudes."}]),
S(7,"You go into a clothing store and look up. There's a TV. With a grandma and a princess on it. Damn. They're good.",[B("You go","zdtv",[M(pose="wave"),G()],marks=["TV","grandma"]),B("Damn","zdgood",[M(),G(mood="scared")],hit=True)],says=[{"who":"secondary","text":"Damn. They're good."}]),
S(8,"So you split up. You sneak through a hallway full of lasers, find a keypad, and somehow, you know the code. B seven. I'm in.",[B("So you","zdsplit",[M(pose="run"),G(pose="run")]),B("You sneak","zdlaser",[M(pose="sneak")]),B("find","zdpad",marks=["B"],snd=[["ding",1.6,0.5]]),B("I'm","zdin",hit=True)]),
S(9,"Your chips got stuck.",[B("Your","zdstuck",[M(pose="facepalm")],snd=[["thud",0.6,0.7]])]),
S(10,"Then Gary calls. They're shooting at me! You hide behind a microwave. A bullet goes past your face, in slow motion.",[B("Then","zdcall",[M(),G(pose="phone")],marks=["shooting"]),B("You hide","zdmicro",[M(pose="hide")]),B("A bullet","zdbullet",[M(pose="recoil",mood="shock")],snd=[["whoosh",0.3,0.7]])],says=[{"who":"secondary","text":"They're shooting at me!"}],figurative=["shooting"]),
S(11,"Why does it smell like butter? It's a guy making popcorn.",[B("Why","zdbutter"),B("It's","zdpop",snd=[["ding",0.2,0.5]])]),
S(12,"Then the floor shakes. Get in the ^fucking train! You're doing a hundred miles an hour! You look left. A mall cop is walking next to you.",[B("Then","zdgetin",[M(),G(pose="scream")],marks=["Get"]),B("You're","zdhundred",[M(pose="cheer"),G(pose="scream")],snd=[["whoosh",0.1,0.8]]),B("You look","zdkid",[M(),M("cop",0.8,pose="walk")],marks=["mall"])],says=[{"who":"secondary","text":"Get in the ^fucking train!"}]),
S(13,"Relax, I got us a driver. A black car pulls up. Both packages secured. Gary, put your seat belt on. Mom?!",[B("Relax","zddriver",[M(),G(pose="point")],marks=["pulls"]),B("Both","zdmom",[M(),M("mom",0.8)],marks=["Gary"],shows="flight"),B("Mom","zdmomq",[M(pose="recoil",mood="shock")],hit=True)],says=[{"who":"secondary","text":"Relax, I got us a driver."},{"who":"mom","text":"Both packages secured. Gary, put your seat belt on."}]),
S(14,"You finally get home. Nobody followed you. Then your phone lights up. How was your visit today?",[B("You finally","zdhome",[M(pose="stretch"),G(pose="cheer")],marks=["Nobody"]),B("Then","zdphone",marks=["How"],snd=[["ding",0.9,0.7]])]),
S(15,"Bro. You brought them to the ^fucking house.",[B("Bro","zdend",[M(pose="write",mood="scared"),G(pose="point",mood="angry")],marks=["brought"])],says=[{"who":"secondary","text":"Bro. You brought them to the ^fucking house."}]),
]
EP("2027-01-04-mall-paranoia-01-en","What If You And Gary Thought The Mall Was Following You?",sc,exp={"cast":"secondary"},
   experiment="réplica del vídeo de la paranoia en el centro comercial (Luis, 30-12)",comment_hook="Etiqueta al amigo que elegiría ir de princesa")
