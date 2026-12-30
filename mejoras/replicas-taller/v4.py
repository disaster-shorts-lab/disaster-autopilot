from lib2 import *
IN={"indoor":True,"dress":False,"windows":False,"walls":False}
OUT={"indoor":False,"dress":False,"life":False,"ground":"#6cbc58","floor":"#6cbc58","sky":["#4fa8ee","#cfeaff"],"horizon":"#cfeaff","walls":False,"fore":False}
def P(name,desc,props,base=IN,**kw):
    d=dict(base); d.update(kw); d.update({"name":name,"desc":desc,"props":props}); return d
def H(x,z,ry,seq,**kw): return A("hero",x,z,ry,seq,**kw)
RI=lambda **k: ["cake_diner",0,0,0,dict({"name":"RICO'S","c":"#a8523a","booth":"#c02a34"},**k)]
DI=lambda **k: ["cake_diner",0,0,0,dict({"name":"DINER","c":"#8fd0b8","booth":"#d6303a","wall":"tile","neon":"#ff5a6a","top":"#f0f0ea"},**k)]
TA=lambda **k: ["cake_diner",0,0,0,dict({"name":"TACOS","c":"#f0b03a","booth":"#2f7a4a","wall":"plain","neon":"#d6303a"},**k)]
FA=lambda **k: ["cake_diner",0,0,0,dict({"name":"LE CAKE","c":"#2f5a4a","booth":"#7a1f34","wall":"plain","neon":"#ffd88a","top":"#ffffff"},**k)]
def cake(x=0,z=0.35,y=0.795,**k): return ["candle_cake",x,z,0,dict({"y":y,"s":1.15},**k)]
W1=lambda x,z,ry,seq,**k: A("marcus",x,z,ry,seq,**k); W2=lambda x,z,ry,seq,**k: A("cashier",x,z,ry,seq,**k)
BE=lambda x,z,ry=0,y=0.97,s=1: ["long_beard",x,z,ry,{"y":y,"c":"#f2f0ea","len":0.62}]
OLD=dict(gray=True)
KIT=[["kitchen_run",0,-2.4,0,{"w":4.4,"c":"#f0a088"}],["table",0,0.45,0,{"w":1.8,"d":0.8,"h":0.75,"c":"#9ac078"}]]
pl=[
P("mclie","a restaurant with a FREE CAKE poster: he tells the waitress with one hand on his heart that it is his birthday, she writes it down",[RI(),
  H(-0.35,-0.45,0.3,[{"t":0,"pose":"point","mood":"happy","seat":True},{"t":"m0","pose":"thumbs_up","mood":"smug","seat":True}],y=0.1),W2(0.85,0.05,-0.5,[{"t":0,"pose":"clap","mood":"happy"},{"t":"m0","pose":"write","mood":"happy"}]),
  cam(0.1,0,1.45,5.4,via=[["m0",{"d":4.7}]])],wall="#a8523a",floor="#7a4a30"),
P("mcsing","the whole restaurant sings around his table, a pink cake with a candle, he smiles",[RI(),cake(0,n=1),
  H(0,-0.45,0,[{"t":0,"pose":"clap","mood":"happy","seat":True}],y=0.1),W2(0.95,-0.1,-0.4,[{"t":0,"pose":"cheer","mood":"happy"}]),W1(-0.98,-0.1,0.4,[{"t":0,"pose":"cheer","mood":"happy"}]),A("otis",0.5,-1.45,0,[{"t":0,"pose":"clap","mood":"happy"}],y=0.35),A("bernice",-0.55,-1.45,0,[{"t":0,"pose":"clap","mood":"love"}],y=0.35),
  cam(0,-0.2,1.4,6.0,to={"d":5.4},T=1.6,lin=True)],wall="#a8523a",floor="#7a4a30"),
P("mcolder","close on him: a puff and he is suddenly older, a gray hair, his back cracks, he looks at his hands",[RI(table=False),["egg_spark",0,0,0,{}] if False else ["candle_cake",1.5,-0.6,0,{"y":0.5}],
  H(0,0,0,[{"t":0,"pose":"stand","mood":"happy"},{"t":"m0","pose":"recoil","mood":"shock"}],lead=0.5),
  cam(0,0,1.45,4.2,via=[["m0",{"d":3.2}]])],wall="#a8523a",floor="#7a4a30"),
P("mcgenius","he realizes it, taps his head with a finger like a genius with the cake plate in his hand",[RI(table=False),
  H(0,0,0,[{"t":0,"pose":"think","mood":"confused"},{"t":"m0","pose":"flex","mood":"smug"}]),
  cam(0,0,1.4,3.8,via=[["m0",{"d":3.3}]])],wall="#a8523a",floor="#7a4a30"),
P("mcnext","another restaurant, a green diner: another cake arrives, he eats it with his hands",[DI(),cake(0.1,c="#8a5a3a"),["plate_stack",-0.72,0.3,0,{"y":0.795,"n":5}],
  H(0,-0.45,0,[{"t":0,"pose":"clap","mood":"happy","seat":True},{"t":"m0","pose":"eat","mood":"love","prop":"cake_slice","seat":True}],y=0.1,**OLD),W1(1.0,-0.1,-0.5,[{"t":0,"pose":"cheer","mood":"happy"}]),
  cam(0.1,-0.1,1.4,5.4,to={"d":4.8},T=1.6,lin=True)],wall="#8fd0b8",floor="#e8e4d8"),
P("mcex","an empty apartment with marks of the furniture on the wall and only a plastic fork: his ex took it all",[["wall_art",0,-3.02,0,{"items":[["paper",-1.1,2.8,0.9,0.7,0,{"c":"#e8dcc0"}] if False else ["poster",-1.1,2.8,0.9,0.7,0,{"t":"SHE TOOK|THE TV","head":"#8a8a8a"}],["poster",1.1,2.8,0.9,0.7,0,{"t":"AND THE|CAT","head":"#8a8a8a"}]]}],
  H(0,0,0,[{"t":0,"pose":"shrug","mood":"sad"}]),
  cam(0,0,1.35,5.2,to={"d":4.6},T=1.6,lin=True)],wall="#d8c49a",floor="#a8845a"),
P("mcretire","a taco place: he is an old man with gray hair behind towers of plates and calls his boss on the phone",[TA(),["plate_stack",-0.85,0.25,0,{"y":0.795,"n":24}],["plate_stack",0.8,0.2,0,{"y":0.795,"n":19}],cake(0.3,0.42,c="#ffd86a",s=0.95),
  H(-0.05,-0.45,0,[{"t":0,"pose":"phone","mood":"happy","seat":True,"voice":"main"}],y=0.1,**OLD),
  cam(0,-0.1,1.4,5.0,to={"d":4.3},T=2.0,lin=True)],wall="#f0b03a",floor="#c0683a"),
P("mcboss","his boss in the office with the phone, he does not understand anything",[["table",0,0.4,0,{"w":1.9,"d":0.8,"h":0.75,"c":"#5a3a24"}],["wall_art",0,-3.02,0,{"items":[["poster",0,3.0,1.6,0.6,0,{"t":"WORK HARDER","head":"#1d3a6a"}]]}],
  A("boss",0,-0.35,0,[{"t":0,"pose":"phone","mood":"confused","voice":"boss"},{"t":0.9,"pose":"scream","mood":"angry","voice":"boss"}]),
  cam(0,-0.2,1.45,4.8,to={"d":4.2},T=1.6,lin=True)],wall="#8a9ab8",floor="#5a6070"),
P("mclunch","close on him at the taco place: he hangs up very calm with frosting on his gray beard",[TA(),["plate_stack",-0.85,0.25,0,{"y":0.795,"n":26}],["plate_stack",0.8,0.2,0,{"y":0.795,"n":21}],
  H(0,-0.45,0,[{"t":0,"pose":"phone","mood":"smug","seat":True,"voice":"main"}],y=0.1,**OLD),
  cam(0,-0.3,1.5,3.6,to={"d":3.1},T=1.4,lin=True)],wall="#f0b03a",floor="#c0683a"),
P("mcid","a fancy dark restaurant: the waiter compares his ID card with his face, he has a long white beard",[FA(),cake(0.55,c="#ffffff"),
  H(-0.3,-0.45,0.25,[{"t":0,"pose":"give","mood":"happy","seat":True},{"t":"m0","pose":"shrug","mood":"smug","seat":True}],y=0.1,**OLD),BE(-0.22,-0.1,0.25,1.0),W1(0.95,-0.05,-0.5,[{"t":0,"pose":"read","mood":"confused","voice":"n_dad"},{"t":"m0","pose":"point","mood":"shock"}],prop="card"),
  cam(0.1,-0.1,1.45,5.2,via=[["m0",{"d":4.5}]])],wall="#2f5a4a",floor="#5a2a24"),
P("mcmom","the door of his mom's house: she opens and sees an old man older than her with a cane",[["door",0.95,-1.9,0,{"c":"#ffffff"}],["plant",-1.6,-1.8,0,{}],
  A("mom",0.62,-0.2,-0.45,[{"t":0,"pose":"recoil","mood":"shock"},{"t":"m0","pose":"scream","mood":"angry"}]),H(-0.6,0.05,0.45,[{"t":0,"pose":"wave","mood":"happy"},{"t":"m0","pose":"point","mood":"angry"}],prop="cane",**OLD),BE(-0.48,0.4,0.45),
  cam(0,0,1.4,5.4,via=[["m0",{"d":4.7}]])],wall="#c8d8b8",floor="#a8845a"),
P("mcground","he points to the stairs with a finger, his mom goes away like a grounded teenager with her arms crossed",[["door",1.1,-1.9,0,{"c":"#ffffff"}],["plant",-1.6,-1.8,0,{}],
  H(-0.45,0.1,0.5,[{"t":0,"pose":"point","mood":"angry"}],prop="cane",**OLD),BE(-0.33,0.45,0.5),A("mom",0.65,-0.35,0.2,[{"t":0,"pose":"cross_arms","mood":"angry"}]),
  cam(0,0,1.4,4.8,to={"d":4.3},T=1.4,lin=True)],wall="#c8d8b8",floor="#a8845a"),
P("mcmomsing","the kitchen: his mom sings to him with a cake, angry, and his face falls on the table",KIT+[cake(0.1,0.5,0.77,c="#fff0c0"),
  A("mom",-0.75,-0.35,0.4,[{"t":0,"pose":"clap","mood":"angry"},{"t":"m0+.3","pose":"cover","mood":"shock"}]),H(0.45,-0.3,-0.15,[{"t":0,"pose":"stand","mood":"happy"},{"t":"m0","pose":"recoil","mood":"shock"}],**OLD),BE(0.42,0.05,-0.15),
  cam(0,-0.1,1.35,5.4,via=[["m0",{"d":4.9}]])],wall="#ffe0d0",floor="#d8c8a0"),
P("mcdie","the kitchen: he falls on the floor with his tongue out, his mom covers her mouth, the cake is still lit",KIT[:1]+[["candle_cake",9,0,0,{}],
  H(0.1,0.25,0.2,[{"t":0,"pose":"stand","mood":"confused"},{"t":0.15,"pose":"fall","mood":"cry"},{"t":1.0,"pose":"lie","mood":"cry"}],take="soul",**OLD),A("mom",-0.75,-0.4,0.4,[{"t":0,"pose":"stand","mood":"angry"},{"t":0.5,"pose":"cover","mood":"shock"}]),
  cam(0,0,1.15,5.6,to={"d":5.0},T=1.6,lin=True)],wall="#ffe0d0",floor="#d8c8a0"),
P("mcdoc","the hospital: he sits up in bed with a gasp, the doctor shows him an oxygen tank and one finger",[["hosp_bed",-0.4,-1.0,0,{}],["heart_monitor",1.35,-1.4,-0.2,{}],["oxy_tank",0.12,0.35,0,{}],["wall_art",0,-3.02,0,{"items":[["poster",0,3.0,1.7,0.5,0,{"t":"EMERGENCY","head":"#d6303a"}]]}],
  H(-0.55,0.05,0.35,[{"t":0,"pose":"recoil","mood":"shock"},{"t":"m0","pose":"stand","mood":"scared"}],**OLD),BE(-0.45,0.4,0.35),A("doctor",0.75,-0.1,-0.4,[{"t":0,"pose":"point","mood":"happy"},{"t":"m0","pose":"thumbs_up","mood":"smug"}]),
  cam(0.05,0,1.35,5.2,via=[["m0",{"d":4.5}]])],wall="#a8d8c8",floor="#8ab0b8"),
P("mctown","the garden of the house with a banner HAPPY 100TH: the whole town sings around a giant cake with a hundred candles",[["party_house",0,0,0,{}],["hundred_cake",0,1.0,0,{"s":0.8}],
  A("mom",-0.55,-0.6,0.1,[{"t":0,"pose":"cheer","mood":"happy"}],y=0.18),H(0.35,-0.6,-0.1,[{"t":0,"pose":"wave","mood":"happy"}],y=0.18,**OLD),BE(0.3,-0.25,-0.1,1.08),
  A("doctor",-1.35,0.2,0.35,[{"t":0,"pose":"clap","mood":"happy"}]),A("cashier",1.35,0.2,-0.35,[{"t":0,"pose":"cheer","mood":"happy"}]),A("marcus",1.95,-0.2,-0.4,[{"t":0,"pose":"clap","mood":"happy"}]),A("otis",-1.95,-0.2,0.4,[{"t":0,"pose":"cheer","mood":"happy"}]),
  cam(0,0,1.6,8.4,to={"d":7.6},T=1.8,lin=True,depth=60)],OUT),
P("mcname","close on the people: they stop singing and look at each other, nobody knows his name",[["party_house",0,-1.0,0,{}],
  A("doctor",-1.0,0.1,0.5,[{"t":0,"pose":"cheer","mood":"happy"},{"t":"m0-.3","pose":"shrug","mood":"confused"}]),A("cashier",-0.32,-0.25,0.2,[{"t":0,"pose":"clap","mood":"happy"},{"t":"m0-.2","pose":"think","mood":"confused"}]),A("marcus",0.4,0.05,-0.3,[{"t":0,"pose":"cheer","mood":"happy"},{"t":"m0-.1","pose":"shrug","mood":"confused"}]),A("otis",1.08,-0.2,-0.5,[{"t":0,"pose":"clap","mood":"happy"},{"t":"m0-.25","pose":"look","mood":"confused"}]),
  cam(0,0,1.4,5.8,via=[["m0",{"d":5.0}]],depth=60)],OUT),
P("mccandles","he stands in front of the giant cake with a hundred candles, takes air and coughs",[["party_house",0,-1.2,0,{}],["hundred_cake",0.45,0.35,0,{"s":0.85}],
  H(-0.85,0.1,0.75,[{"t":0,"pose":"recoil","mood":"shock"},{"t":"m0","pose":"plead","mood":"sad"}],**OLD),BE(-0.66,0.42,0.75),
  cam(-0.05,0,1.3,5.8,via=[["m0",{"d":5.2}]],depth=60)],OUT),
P("mctank","he has an idea and points the oxygen tank at the candles, everybody behind says no with their hands",[["party_house",0,-1.2,0,{}],["hundred_cake",1.0,0.35,0,{"s":0.8}],["oxy_tank",-0.42,0.45,0,{"blow":"m0+.1"}],
  H(-0.95,0.1,0.75,[{"t":0,"pose":"point","mood":"happy"},{"t":"m0","pose":"flex","mood":"smug"}],**OLD),BE(-0.76,0.42,0.75),A("mom",0.1,-0.9,0,[{"t":0,"pose":"panic","mood":"scared"}]),A("doctor",-0.6,-1.1,0.2,[{"t":0,"pose":"panic","mood":"scared"}]),
  cam(0,0,1.3,6.0,via=[["m0",{"d":5.3}]],depth=60)],OUT),
P("mcboom","a giant ball of fire where the cake was, pieces of cake fly everywhere",[["party_house",0,-1.2,0,{}],["cake_boom",0,0.2,0,{"at":0.02,"s":1.5}],
  cam(0,0,1.7,8.0,to={"d":7.4},T=1.4,lin=True,depth=60)],OUT),
P("mcout","the burnt garden: everybody lies on the grass black with smoke, he is the only one standing",[["party_house",0,-1.2,0,{"burnt":True}],
  A("mom",-1.35,-0.2,0.5,[{"t":0,"pose":"lie","mood":"confused"}]),A("doctor",1.3,-0.35,-0.5,[{"t":0,"pose":"lie","mood":"confused"}]),A("otis",0.75,0.75,-0.3,[{"t":0,"pose":"lie","mood":"confused"}]),
  H(-0.1,0,0,[{"t":0,"pose":"stand","mood":"shock"},{"t":"m0","pose":"shrug","mood":"scared"}],take="burnt",**OLD),
  cam(0,0,1.25,6.4,via=[["m0",{"d":5.6}]],depth=60)],OUT,sky=["#8a8a9a","#c8c0b8"],horizon="#c8c0b8"),
P("mcask","a waitress walks through the smoke with a tray and a cake with one candle and asks; he slowly raises his hand",[["party_house",0,-1.2,0,{"burnt":True}],["candle_cake",0.55,0.45,0,{"y":1.02,"s":1.0}],
  W2(0.8,0.0,-0.35,[{"t":0,"pose":"give","mood":"happy","voice":"cashier"}]),H(-0.6,0.1,0.35,[{"t":0,"pose":"stand","mood":"shock"},{"t":"m0-.5","pose":"stand","mood":"smug","glance":"cam"},{"t":"m0","pose":"wave","mood":"happy"}],take="burnt",**OLD),
  cam(0.05,0,1.4,5.0,via=[["m0",{"x":-0.3,"d":3.9}]],depth=60)],OUT,sky=["#8a8a9a","#c8c0b8"],horizon="#c8c0b8"),
]
places(pl)
O=dict; c2=lambda w,**k:[M(),M(w,0.8,**k)]
sc=[
S(1,"You tell the waitress it's your birthday. It's not. You just want the free cake.",[B("You tell","mclie",c2("cashier"),head="IT'S NOT YOUR BIRTHDAY",hi="FREE CAKE",marks=["not"])]),
S(2,"The whole restaurant sings. The song ends. And you turn a year older. Wait. So technically, you didn't lie. ^Fucking genius.",[
  B("The whole","mcsing",c2("cashier",pose="cheer"),snd=[["cheer",0.2,0.4]]),B("The song","mcolder",[M()],marks=["older"]),B("Wait","mcgenius",[M(pose="think")],marks=["Fucking"])]),
S(3,"So you go next door. Another cake. Another year. That's a fair price. Your ex took five years, and there was no ^damn cake.",[
  B("So you","mcnext",c2("cashier"),marks=["cake"]),B("Your ex","mcex",[M(pose="shrug",mood="sad")])]),
S(4,"By three o'clock, you're sixty-five. So you call your boss and retire. He says, you're twenty-nine! Not since lunch.",[
  B("By three","mcretire",[M(pose="phone")],marks=["boss"]),B("He says","mcboss",c2("boss",pose="phone")),B("Not since","mclunch",[M(pose="phone")],hit=True)],says=[{"who":"boss","text":"you're twenty-nine!"}]),
S(5,"At dinner, the waiter checks your ID and asks for your grandson.",[B("At dinner","mcid",c2("cashier"),marks=["grandson"])],figurative=["asks"]),
S(6,"So you go to your mom's house. You're older than your mom now. So you ground her.",[
  B("So you","mcmom",c2("mom",pose="recoil"),marks=["older"]),B("So you ground","mcground",c2("mom",pose="stand",mood="angry"),hit=True)]),
S(7,"She sings anyway, and you turn ninety-nine. You die for a minute.",[B("She sings","mcmomsing",c2("mom",pose="clap",mood="angry"),marks=["ninety-nine"]),B("You die","mcdie",c2("mom",pose="cover",mood="shock"),hit=True,snd=[["thud",0.5,0.7]])]),
S(8,"The doctor gives you an oxygen tank and one more birthday. That's one ^fucking song.",[B("The doctor","mcdoc",c2("doctor"),marks=["one"],shows="doctor")]),
S(9,"So the whole town comes to sing it. Happy birthday, dear... Nobody knows your name.",[
  B("So the","mctown",c2("mom",pose="cheer"),snd=[["cheer",0.2,0.5]]),B("Happy","mcname",c2("doctor",pose="shrug"),marks=["Nobody"],snd=[["crickets",1.6,0.5]])]),
S(10,"A hundred candles. And you have no breath left. But you do have a whole tank of oxygen. Boom.",[
  B("A hundred","mccandles",[M(pose="recoil")],marks=["breath"]),B("But you","mctank",c2("mom",pose="panic",mood="scared"),marks=["oxygen"]),B("Boom","mcboom",[M(pose="recoil",mood="shock")],hit=True,snd=[["collapse",0.02,0.8]])],seen={"candles":"hundred_cake"}),
S(11,"The candles are out. So is the whole town. Then a waitress walks by. Hi! Is it anybody's birthday? ...Yeah.",[
  B("The candles","mcout",[M(pose="shrug",mood="scared")],marks=["town"]),B("Then a","mcask",c2("cashier",pose="give"),marks=["Yeah"])],says=[{"who":"cashier","text":"Hi! Is it anybody's birthday?"}]),
]
EP("2026-12-31-free-birthday-cake-01-en","What If Every Free Birthday Cake Made You A Year Older?",sc,exp={"cast":"crowd"},
   experiment="réplica del vídeo de la tarta gratis de cumpleaños (Luis, 30-12)",comment_hook="¿Cuántos cumpleaños falsos has celebrado por la tarta gratis?")
