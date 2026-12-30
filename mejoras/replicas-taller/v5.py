from lib2 import *
IN={"indoor":True,"dress":False,"windows":False,"walls":False}
OUT={"indoor":False,"dress":False,"life":False,"ground":"#6cbc58","floor":"#6cbc58","sky":["#4fa8ee","#cfeaff"],"horizon":"#cfeaff","walls":False,"fore":False}
ST=dict(OUT,ground="#5a5f6c",floor="#5a5f6c")
def P(name,desc,props,base=IN,**kw):
    d=dict(base); d.update(kw); d.update({"name":name,"desc":desc,"props":props}); return d
def H(x,z,ry,seq,**kw): kw.setdefault("state","drunk"); return A("hero",x,z,ry,seq,**kw)
WI=lambda x,z,ry,seq,**k: A("n_mom",x,z,ry,seq,**k); K1=lambda x,z,ry,seq,**k: A("n_brother",x,z,ry,seq,**k); K2=lambda x,z,ry,seq,**k: A("n_sister",x,z,ry,seq,**k)
DAD=lambda x,z,ry,seq,**k: A("n_dad",x,z,ry,seq,**k)
PH=[{"t":0,"pose":"write","mood":"bored","prop":"smartphone"}]
FAM=["wall_art",0,-3.02,0,{"items":[["frame",0,2.75,1.5,0.95,0,{"of":"family","c":"#b8802a"}]]}]
KIT=[["kitchen_run",0,-2.4,0,{"w":4.4,"c":"#5fb8a0"}],["table",0,0.45,0,{"w":2.0,"d":0.8,"h":0.75,"c":"#e0a860"}]]
far=dict(depth=70)
pl=[
P("dbbed","a bedroom at night: he falls into the bed, next to him a woman with a phone says goodnight without looking",[["bed_front",0,-0.1,0,{"c":"#d6483a","w":2.2}],H(-0.52,-0.62,0.2,[{"t":0,"pose":"wave","mood":"happy"},{"t":"m0","pose":"look","mood":"love","glance":"right"}]),WI(0.52,-0.62,-0.1,PH),
  cam(0,-0.4,1.35,5.0,via=[["m0",{"d":4.4}]])],wall="#d8c8b0",floor="#8a3a3a"),
P("dbwait","close on him in the bed: his eyes open wide, he looks at her and at the camera",[["bed_front",0,-0.6,0,{"c":"#d6483a","w":2.2,"cast":[["hero",0,"panic","shock"]],"sy":0.12}],["wall_art",0,-3.02,0,{"items":[["poster",0,2.9,1.5,0.6,0,{"t":"THE MILLERS","head":"#b8802a"}]]}],
  cam(0,-0.4,1.4,3.6,to={"d":2.9},T=1.4,lin=True)],wall="#d8c8b0",floor="#8a3a3a"),
P("dbstay","he pulls the blanket up to his chin and shrugs, very comfortable, the woman does not look",[["bed_front",0,-0.6,0,{"c":"#d6483a","w":2.2,"cast":[["hero",-0.5,"shrug","smug"],["n_mom",0.5,"look","bored"]],"sy":0.12}],["wall_art",0,-3.02,0,{"items":[["poster",0,2.9,1.5,0.6,0,{"t":"THE MILLERS","head":"#b8802a"}]]}],
  cam(-0.1,-0.4,1.35,4.6,to={"d":4.0},T=1.4,lin=True)],wall="#d8c8b0",floor="#8a3a3a"),
P("dbsame","the neighborhood from the air: twenty identical houses, one arrow says YOU and another YOUR HOUSE",[["same_houses",0,0,0,{"rows":4,"cols":5,"here":[2,0],"you":[3,1],"at":"m0"}],
  cam(0.8,-3,1.5,24,pitch=0.52,via=[["m0",{"d":21,"x":1.6}]],depth=120)],OUT),
P("dbdog","the back door: he crawls in through the dog door, half of him inside",[["dog_door",0,-1.0,0,{"open":[[0,0],["m0",1]]}],["plant",-1.5,-1.2,0,{}],
  H(0.0,0.35,2.9,[{"t":0,"pose":"crawl","mood":"happy"}]),A("dog",0.95,0.2,-0.6,[{"t":0,"pose":"sit","mood":"confused"}]),
  cam(0.2,-0.3,1.0,5.4,to={"d":4.8},T=1.4,lin=True,**far)],OUT,walls=False),
P("dbrobe","the kitchen in the morning: he walks in with dad's burgundy robe and a mug, the family looks at their phones",KIT+[
  H(-0.95,-0.45,0.6,[{"t":0,"pose":"wave","mood":"happy","voice":"main"},{"t":"m0","pose":"drink","mood":"smug","prop":"mug"}],robe=True),WI(0.15,-0.45,0,PH),K1(0.7,-0.45,-0.15,PH),K2(1.2,-0.45,-0.3,PH),
  cam(0,-0.3,1.4,5.8,via=[["m0",{"d":5.2}]])],wall="#f4ecc8",floor="#a8d0c8"),
P("dbgenius","close on him in the robe with the mug that says DAD: very proud",[["kitchen_run",0,-2.4,0,{"w":4.4,"c":"#5fb8a0"}],
  H(0,0,0,[{"t":0,"pose":"flex","mood":"smug"}],robe=True),
  cam(0,0,1.4,3.8,to={"d":3.2},T=1.3,lin=True)],wall="#f4ecc8",floor="#a8d0c8"),
P("dbsaus","he gives one sausage to the dog under the table, the dog takes the whole plate",[["kitchen_run",0,-2.4,0,{"w":4.4,"c":"#5fb8a0"}],["table",-0.1,-0.35,0,{"w":1.3,"d":0.6,"h":0.62,"c":"#e0a860"}],["sausage_plate",-0.05,-0.25,0,{"y":0.64,"gone":"m1"}],["big_dog",0.95,0.2,-0.5,{}],
  H(-0.75,0.1,0.6,[{"t":0,"pose":"give","mood":"smug"},{"t":"m1+.1","pose":"recoil","mood":"shock"}],robe=True),
  cam(0.18,0,1.2,5.8,via=[["m1",{"d":5.3,"x":0.3}]])],wall="#f4ecc8",floor="#a8d0c8"),
P("dbvan","a black van in front of the house: two cops with vests take him by the arms, he is in the robe",[["black_van",0.4,-3.6,0,{"text":"B.S."}],["same_houses",0,-9,0,{"rows":1,"cols":5}],
  A("cop",-0.95,0.0,0.4,[{"t":0,"pose":"grab","mood":"angry"}]),A("detective",0.95,0.0,-0.4,[{"t":0,"pose":"grab","mood":"angry"}]),H(0,0.1,0,[{"t":0,"pose":"panic","mood":"scared"},{"t":"m0","pose":"plead","mood":"scared"}],robe=True),
  cam(0,0,1.4,6.0,to={"d":5.4},T=1.8,lin=True,**far)],ST),
P("dbpray","inside the van: he prays with his hands together between two cops",[["van_bench",0,-0.5,0,{}],
  H(0,-0.3,0,[{"t":0,"pose":"plead","mood":"scared","seat":True}],robe=True),A("cop",-0.95,-0.3,0.15,[{"t":0,"pose":"sit","mood":"neutral"}]),A("detective",0.95,-0.3,-0.15,[{"t":0,"pose":"sit","mood":"neutral"}]),
  cam(0,-0.3,1.4,4.4,to={"d":3.7},T=1.4,lin=True)],wall="#4a5060",floor="#3a3f4c"),
P("dbwork","the door of the house: he opens in the robe and sees a black van with red and blue lights",[["same_houses",0,-9,0,{"rows":1,"cols":5}],["black_van",0.7,-3.8,0,{"text":"B.S."}],
  H(-0.6,0.2,0.5,[{"t":0,"pose":"drink","mood":"happy","prop":"mug"},{"t":"m0","pose":"recoil","mood":"shock"},{"t":1.1,"pose":"recoil","mood":"shock"}],robe=True),
  cam(0,0,1.4,6.2,to={"d":5.6},T=1.8,lin=True,**far)],ST),
P("dbnope","inside the van: he prays between two very serious cops, a sign on the wall says BOMB SQUAD",[["bench",0,-0.75,0,{"w":2.6}] if False else ["van_bench",0,-0.5,0,{}],["wall_art",0,-3.02,0,{"items":[["poster",0,2.55,1.9,0.7,0,{"t":"BOMB SQUAD","head":"#d6303a"}]]}],
  H(0,-0.3,0,[{"t":0,"pose":"plead","mood":"scared","seat":True},{"t":"m0","pose":"sit","mood":"shock"}],robe=True),A("cop",-0.95,-0.3,0.15,[{"t":0,"pose":"sit","mood":"neutral"}]),A("detective",0.95,-0.3,-0.15,[{"t":0,"pose":"sit","mood":"neutral"}]),
  cam(0,-0.3,1.4,5.0,via=[["m0",{"d":4.2}]])],wall="#4a5060",floor="#3a3f4c"),
P("dbsuit","in the street: they put him in a giant green suit, the helmet falls on his head",[["black_van",0.4,-3.4,0,{"text":"B.S."}],["shop_street",0,-6,0,{"shops":["BANK","DELI","HOTEL","BOOKS","TOYS"]}],
  A("cop",-0.92,-0.35,0.5,[{"t":0,"pose":"thumbs_up","mood":"happy"}]),A("detective",0.92,-0.35,-0.5,[{"t":0,"pose":"clap","mood":"happy"}]),H(0,0.1,0,[{"t":0,"pose":"stand","mood":"confused"},{"t":"m0","pose":"thumbs_up","mood":"smug"}],bombsuit="dark"),
  cam(0,0,1.4,5.8,via=[["m0",{"d":5.0}]],**far)],ST),
P("dbbomb","a briefcase with a red countdown in the middle of the empty street",[["shop_street",0,-3.5,0,{"shops":["BANK","DELI","HOTEL","BOOKS","TOYS"]}],["bomb_case",0,0,0,{"s":1.5,"n":30,"wires":1}],
  cam(0,0,0.75,3.8,pitch=0.16,to={"d":2.9},T=1.8,lin=True,**far)],ST),
P("dbeight","close-up: eight identical red wires and the pliers shaking over them",[["shop_street",0,-3.5,0,{"shops":["BANK","DELI","HOTEL","BOOKS","TOYS"]}],["bomb_case",0,0,0,{"s":2.2,"n":22,"wires":8}],["big_pliers",-0.25,0.35,0,{"y":1.25,"s":1.5}],
  cam(0,0,0.8,3.4,pitch=0.24,to={"d":2.7},T=1.8,lin=True,**far)],ST),
P("dbeighttwo","close-up: eight identical red wires and the pliers shaking over them",[["shop_street",0,-3.5,0,{"shops":["BANK","DELI","HOTEL","BOOKS","TOYS"]}],["bomb_case",0,0,0,{"s":2.2,"n":7,"wires":8}],["big_pliers",-0.25,0.35,0,{"y":1.25,"s":1.5}],
  cam(0,0,0.8,3.4,pitch=0.24,to={"d":2.7},T=1.8,lin=True,**far)],ST),
P("dbcall","he kneels in the green suit by the bomb and talks on the phone sweating",[["shop_street",0,-3.5,0,{"shops":["BANK","DELI","HOTEL","BOOKS","TOYS"]}],["bomb_case",0.75,0.35,-0.3,{"s":0.8,"n":15,"wires":8}],
  H(-0.35,0,0.15,[{"t":0,"pose":"phone","mood":"scared"}],bombsuit="dark"),
  cam(0.1,0,1.25,4.8,to={"d":4.3},T=1.3,lin=True,**far)],ST),
P("dbbark","the kitchen at home: the dog answers the phone and barks twice",[["kitchen_run",0,-2.4,0,{"w":4.4,"c":"#5fb8a0"}],["table",0,0.3,0,{"w":1.3,"d":0.7,"h":0.5,"c":"#e0a860"}],["dog_phone",0,0.3,0,{"y":0.5}] if False else ["sausage_plate",0.4,0.35,0,{"y":0.52,"n":0}],["big_dog",0,-0.45,0,{}],
  cam(0,-0.2,1.0,3.9,to={"d":3.3},T=1.3,lin=True)],wall="#f4ecc8",floor="#a8d0c8"),
P("dbsnip","close-up: the pliers jump and cut the wrong wire, the countdown stops at one",[["shop_street",0,-3.5,0,{"shops":["BANK","DELI","HOTEL","BOOKS","TOYS"]}],["bomb_case",0,0,0,{"s":2.2,"wires":8,"cut":4,"snip":"m0","stop":1}],["big_pliers",0.05,0.35,0,{"y":1.25,"s":1.5,"at":"m0"}],
  cam(0,0,0.8,3.2,pitch=0.24,via=[["m1-.2",{"d":3.2}],["m1+.3",{"y":1.1,"d":2.5}]],**far)],ST),
P("dbhero","he stands up in the green suit with his arms up, the cops jump and cheer",[["shop_street",0,-3.5,0,{"shops":["BANK","DELI","HOTEL","BOOKS","TOYS"]}],["bomb_case",1.5,0.5,-0.4,{"s":0.7,"stop":1,"wires":7}],
  H(0,0.1,0,[{"t":0,"pose":"recoil","mood":"shock"},{"t":"m0","pose":"cheer","mood":"happy"}],bombsuit="dark"),A("cop",-1.1,-0.5,0.4,[{"t":0,"pose":"cheer","mood":"happy"}]),A("detective",1.0,-0.6,-0.4,[{"t":0,"pose":"jump","mood":"happy"}]),
  cam(0,0,1.4,5.4,via=[["m0",{"d":4.7}]],**far)],ST),
P("dbparade","a parade: he waves from a red convertible in the green suit, the dog with sunglasses next to him, a marching band and confetti",[["shop_street",0,-4,0,{"shops":["BANK","DELI","HOTEL","BOOKS","TOYS"]}],["confetti_rain",0,0.6,0,{"at":0,"w":4}],["parade_car",0,0,0,{}],
  H(-0.35,-0.75,0,[{"t":0,"pose":"wave","mood":"happy"}],y=0.75,bombsuit="dark"),A("dog",0.55,-0.7,0,[{"t":0,"pose":"sit","mood":"smug"}],y=1.0,shades=True),
  A("soldier",-1.75,0.2,0.4,[{"t":0,"pose":"clap","mood":"happy"}]),["band_drum",-1.7,0.55,0.2,{"y":0.8,"r":0.32,"text":["TOWN","BAND"]}],A("sister",1.75,0.0,-0.4,[{"t":0,"pose":"cheer","mood":"happy"}]),
  cam(0,0,1.6,7.2,via=[["m0",{"d":6.4}],["m1",{"x":0.35,"y":1.7,"d":4.2}]],**far)],ST),
P("dbmedal","city hall: the mayor at a podium points at the helmet, he is next to him in the green suit",[["city_hall",0,0,0,{"text":"HERO DAY"}],["podium",0.75,0.35,-0.1,{"text":"MAYOR","near":0.95}],
  A("banker",0.75,-0.35,-0.3,[{"t":0,"pose":"clap","mood":"happy"},{"t":"m0","pose":"point","mood":"happy","voice":"boss"}],lead=0.4),H(-0.6,0.0,0.3,[{"t":0,"pose":"thumbs_up","mood":"smug"},{"t":"m0+.3","pose":"recoil","mood":"shock"}],bombsuit="dark"),
  cam(0.05,0,1.5,5.6,via=[["m0",{"d":4.9}]],**far)],ST),
P("dbquiet","he stands without the helmet, only his face with the red cap over the green suit, everybody is quiet",[["city_hall",0,0,0,{"text":"HERO DAY"}],
  H(0,0.1,0,[{"t":0,"pose":"stand","mood":"scared"},{"t":0.8,"pose":"wave","mood":"scared"}],bombsuit="open"),A("banker",1.05,-0.7,-0.4,[{"t":0,"pose":"cover","mood":"shock"}]),A("cop",-1.05,-0.7,0.4,[{"t":0,"pose":"recoil","mood":"shock"}]),
  cam(0,0,1.45,4.8,to={"d":3.7},T=1.6,lin=True,**far)],ST),
P("dbwho","the wife with her phone looks up for the first time, the two kids look at the phone",[["city_hall",0,-1.0,0,{"text":"HERO DAY"}],
  WI(0,0,0,[{"t":0,"pose":"look","mood":"bored","prop":"smartphone"},{"t":"m0-.5","pose":"stand","mood":"shock","prop":"smartphone"},{"t":"m0","pose":"point","mood":"angry","voice":"girlfriend"}]),K1(-0.75,0.15,0.15,PH),K2(0.78,0.15,-0.15,PH),
  cam(0,0,1.35,4.8,via=[["m0",{"d":3.6,"y":1.45}]],**far)],ST),
P("dbreal","at night: the real dad, with the same drunk face, walks into another identical house",[["same_houses",0,-1.5,0,{"rows":1,"cols":3}],
  DAD(-0.8,1.9,1.0,[{"t":0,"pose":"walk","mood":"happy","to":[0.35,0.8],"T":1.8}],state="drunk"),
  cam(0,0.5,1.6,8.0,to={"d":7.2},T=1.8,lin=True,depth=60)],OUT),
P("dbcouch","his living room: the real dad on the couch in his underwear with the controller and pizza, the happiest man alive",[["sofa",0,-0.55,0,{"c":"#3a6ab8","w":2.4}],["wall_art",0,-3.02,0,{"items":[["poster",0,2.6,1.6,0.6,0,{"t":"NO RULES","head":"#2a3a6a"}]]}],
  DAD(0,-0.4,0,[{"t":0,"pose":"sit","mood":"love","prop":"controller"},{"t":"m0","pose":"eat","mood":"love","prop":"pizza_slice","seat":True}],boxers=True,dress={"hood":"#f4f4f2","top":"#f4f4f2","top2":None,"bottom":"#f2c0a0"}),
  cam(0,-0.2,1.25,4.9,via=[["m0",{"d":4.3}]])],wall="#a85a48",floor="#6a4a34"),
P("dbplease","close on the dad with the phone, whispering with a hand on his mouth",[["sofa",0,-0.55,0,{"c":"#3a6ab8","w":2.4}],["wall_art",0,-3.02,0,{"items":[["poster",0,2.6,1.6,0.6,0,{"t":"NO RULES","head":"#2a3a6a"}]]}],
  DAD(0,-0.4,0,[{"t":0,"pose":"phone","mood":"scared","seat":True,"voice":"n_dad"}],boxers=True,dress={"hood":"#f4f4f2","top":"#f4f4f2","top2":None,"bottom":"#f2c0a0"}),
  cam(0,-0.3,1.35,3.6,to={"d":3.0},T=1.8,lin=True)],wall="#a85a48",floor="#6a4a34"),
P("dbend","in front of the house: family photo with the wife, the two kids, the dog and a mortgage sign, he smiles very little",[["same_houses",0,-3.2,0,{"rows":1,"cols":3}],["mortgage_sign",1.35,-0.6,-0.15,{}],
  H(0,-0.1,0,[{"t":0,"pose":"thumbs_up","mood":"happy"},{"t":"m0","pose":"stand","mood":"shock","glance":"right"}],robe=True),WI(-0.72,-0.2,0.1,PH),K1(-1.35,0.0,0.2,PH),K2(0.6,-0.05,-0.1,PH),
  cam(0,0,1.5,7.0,via=[["m0",{"x":0.75,"d":5.2,"y":1.6}]],**far)],OUT),
]
places(pl)
c2=lambda w,**k:[M(state="drunk"),M(w,0.8,**k)]
NI=dict(time_of_day="night")
sc=[
S(1,"You're drunk. You get into bed. Your wife says goodnight. Wait. You don't have a wife.",[B("You're","dbbed",[M(pose="wave",mood="happy",state="drunk"),M("mom",0.8,pose="look")],head="YOUR WIFE SAYS GOODNIGHT",hi="YOU HAVE NO WIFE",marks=["wife"],**NI),B("Wait","dbwait",[M(pose="panic",mood="shock",state="drunk")],hit=True,**NI)]),
S(2,"This is the wrong ^damn house. They all look the same, and you came in through the dog door.",[B("This","dbsame",[M()],marks=["same"],**NI),B("and you","dbdog",c2("dog"),marks=["dog"],**NI)]),
S(3,"So you just live here now. Next morning, you wear dad's robe, and nobody looks up. ^Fucking genius.",[
  B("So you","dbstay",[M(pose="shrug",mood="smug",state="drunk")],**NI),B("Next","dbrobe",c2("mom",pose="look"),marks=["nobody"]),B("Fucking","dbgenius",[M(pose="flex",mood="smug")],hit=True)]),
S(4,"Only the dog knows. So you buy his silence with one sausage. He takes the whole ^damn plate.",[B("Only","dbsaus",c2("dog"),marks=["sausage","takes"])],seen={"plate":"sausage_plate"}),
S(5,"But dad has a job, and a black van is outside. Two guys pull you in. Please be an accountant.",[B("But dad","dbwork",[M(pose="recoil",mood="shock")]),B("Two guys","dbvan",c2("cop",pose="grab")),B("Please","dbpray",c2("cop",pose="sit"))]),
S(6,"Nope. Dad is the bomb squad. They stuff you in a giant suit, and nobody can see your face. Perfect.",[B("Nope","dbnope",c2("cop",pose="sit"),marks=["bomb"]),B("They","dbsuit",c2("cop",pose="thumbs_up"),marks=["nobody"])]),
S(7,"One bomb. Thirty seconds. Just cut the red wire. But you're still drunk. So you see eight red wires.",[B("One","dbbomb",[M()],marks=["Thirty"]),B("But you're","dbeight",[M()],marks=["eight"])],figurative=["cut the red wire"]),
S(8,"You call home for help, and the dog picks up. Two barks. Okay, wire number two.",[B("You call","dbcall",[M(pose="phone",mood="scared")]),B("Two","dbbark",c2("dog"),snd=[["bark",0.15,0.7],["bark",0.6,0.7]]),B("Okay","dbeighttwo",[M()])],figurative=["picks up"]),
S(9,"Then you hiccup and cut the wrong one. It stops at one second. ^Holy ^shit. You're a hero.",[B("Then you","dbsnip",[M()],marks=["wrong","stops"]),B("Holy","dbhero",c2("cop",pose="cheer"),marks=["hero"],snd=[["cheer",0.5,0.6]])]),
S(10,"You get a parade. A marching band. Even the dog gets sunglasses.",[B("You get","dbparade",c2("dog"),marks=["band","dog"],snd=[["cheer",0.1,0.5]])]),
S(11,"The mayor says, now take off the helmet! The whole city goes quiet.",[B("The mayor","dbmedal",c2("boss",pose="point"),marks=["now"]),B("The whole","dbquiet",[M(pose="stand",mood="scared")],hit=True,snd=[["crickets",0.2,0.6]])],says=[{"who":"boss","text":"now take off the helmet!"}]),
S(12,"Your wife finally looks up from her phone. Who the ^hell is that?",[B("Your wife","dbwho",[M(mood="scared"),M("girlfriend",0.8,pose="point",mood="angry")],marks=["Who"])],says=[{"who":"girlfriend","text":"Who the ^hell is that?"}]),
S(13,"So where's the real dad? He was drunk too, so he walked into your house. Now he's on your couch, in his underwear. The happiest man alive.",[B("So where's","dbreal",c2("dad",pose="walk"),marks=["He"],**NI),B("Now he's","dbcouch",c2("dad",pose="sit"),marks=["happiest"])],figurative=["walked into"]),
S(14, "He says, please don't tell them where I am. Congratulations. You have a wife, two kids, and a thirty-year ^fucking mortgage.",[B("He says","dbplease",c2("dad",pose="phone")),B("Congratulations","dbend",c2("mom",pose="look"),marks=["mortgage"])],says=[{"who":"dad","text":"please don't tell them where I am."}]),
]
EP("2026-12-31-wrong-house-dad-01-en","What If You Got So Drunk You Became Another Family's Dad?",sc,exp={"cast":"crowd"},
   experiment="réplica del vídeo de la casa equivocada y el artificiero (Luis, 30-12)",comment_hook="El padre de verdad pide que no digan dónde está; ¿te quedarías con la familia o con el sofá?")
