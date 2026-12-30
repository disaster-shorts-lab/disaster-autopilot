from lib2 import *
SEA={"indoor":False,"dress":False,"life":False,"ground":"#2f9ccc","floor":"#2f9ccc","sky":["#3f9ff0","#cfeaff"],"horizon":"#cfeaff","walls":False,"fore":False}
DK=dict(SEA)
UW=dict(SEA,ground="#ecd290",floor="#ecd290",sky=["#7fe0f4","#1f86c4"],horizon="#4cc4ea")
IN={"indoor":True,"dress":False,"windows":False,"walls":False}
def P(name,desc,props,base=SEA,**kw):
    d=dict(base); d.update(kw); d.update({"name":name,"desc":desc,"props":props}); return d
W=["water",0,-20,0,{"w":300,"d":240}]
def bay(dock=True): return [W,["yacht_bay",0,0,0,{"dock":dock}]]
HER={"top":"#ff4f9a","bottom":"#f4f4f2"}
def G(x,z,ry,seq,**kw): return A("girlfriend",x,z,ry,seq,dress=HER,**kw)
def H(x,z,ry,seq,**kw): return A("hero",x,z,ry,seq,**kw)
def deckbg(): return [["water",0,-66,0,{"w":220,"d":120}],["yacht_bay",0,-2,0,{"z":-60,"boats":False}],["deck_rail",0,0,0,{}]]
S1=dict(motor=1,hull=1,seats=1,eng=1); S2=dict(S1,glass=1,cabin=1); S3=dict(S2,ext=1); S4=dict(S3,resto=1); S5=dict(S4,mega=1,pool=1,mast=1)
def Y(**k): return ["tub_yacht",0,0,0,k]
far=dict(depth=140)
pl=[
P("zqwant","a marina: his girlfriend on the dock points at a private yacht with her suitcase, he looks at his empty wallet",bay()+[
  Y(**dict(S5,name="NOT YOURS"),y=0) if False else ["tub_yacht",3.5,-13,0,dict(S5,name="NOT YOURS")],
  G(0.55,-2.1,-0.3,[{"t":0,"pose":"point","mood":"smug"},{"t":"m0-.1","pose":"cross_arms","mood":"smug"}],y=0.75),["suitcase",1.25,-1.9,0,{"c":"#ff4f9a","y":0.75}],
  H(-0.55,-2.0,0.3,[{"t":0,"pose":"recoil","mood":"shock"},{"t":"m0","pose":"think","mood":"confused"}],y=0.75),
  cam(0,-2.0,2.0,7.6,via=[["m0",{"d":6.6}]],**far)]),
P("zqtub","the bathtub floats next to the dock, he stands in it and bolts a small red motor on",bay()+[Y(motor=[["m0-.1",0],["m0+.2",1]]),
  H(-0.2,0.05,-0.5,[{"t":0,"pose":"hammer","mood":"happy","prop":"hammer"},{"t":"m0+.4","pose":"cheer","mood":"happy"}],y=0.12),
  G(1.5,-2.1,-0.3,[{"t":0,"pose":"cross_arms","mood":"bored"}],y=0.75),
  cam(0.1,-0.4,1.15,5.8,via=[["m0",{"d":5.2}]],**far)]),
P("zqsink","she steps into the bathtub and it sinks with both of them",bay()+[Y(motor=1,sink=[["m0-.1",0],["m0+.9",1]]),
  G(0.35,0.05,-0.2,[{"t":0,"pose":"stand","mood":"disgust"},{"t":"m0","pose":"panic","mood":"shock"}],y=0.12,go=None),
  H(-0.45,0.0,0.3,[{"t":0,"pose":"wave","mood":"happy"},{"t":"m0","pose":"panic","mood":"scared"}],y=0.12),
  cam(0,-0.2,1.1,5.6,via=[["m0",{"d":5.0,"y":0.8}]],**far)]),
P("zqunder","under the water: he and she sink slowly holding their breath, the rubber duck floats by",[["undersea",0,0,0,{}],
  H(-0.55,0,0.35,[{"t":0,"pose":"wave","mood":"scared"}],y=0.9),G(0.55,0,-0.35,[{"t":0,"pose":"cross_arms","mood":"angry"}],y=1.0),
  cam(0,0,1.75,5.8,to={"d":5.3},T=1.6,lin=True)],UW),
P("zqhull","the camera flies around while a pink hull, leather seats and two giant engines drop on the bathtub",bay()+[Y(motor=1,hull=[["m0-.1",0],["m0+.25",1]],seats=[["m1-.1",0],["m1+.2",1]],eng=[["m2-.1",0],["m2+.2",1]]),
  H(-0.4,-2.1,0.2,[{"t":0,"pose":"hammer","mood":"happy","prop":"hammer"},{"t":"m1","pose":"point","mood":"happy"},{"t":"m2","pose":"flex","mood":"smug"}],y=0.75),
  G(1.0,-2.2,-0.2,[{"t":0,"pose":"cross_arms","mood":"bored"},{"t":"m1","pose":"stand","mood":"happy"}],y=0.75),
  cam(0.7,0,1.9,10.5,ry=0.5,pitch=0.2,via=[["m1",{"d":8.8,"ry":0.35,"x":0.9}],["m2",{"d":8.6,"ry":-0.45,"x":-0.6}]],**far)]),
P("zqgas","the pink boat flies over the sea with the bow up and foam everywhere, she sits next to him, a huge wave hits them",bay(False)+[Y(**S1,spray=[[0,0],[0.5,1]]),
  H(1.72,0.5,1.0,[{"t":0,"pose":"sit","mood":"happy"}],y=0.62),G(1.72,-0.5,1.0,[{"t":0,"pose":"cheer","mood":"happy","seat":True},{"t":"m0-.5","pose":"cover","mood":"shock","seat":True}],y=0.62),
  ["yt_wave",3.4,0.9,0.75,{"at":"m0-.75"}],
  cam(1.6,0,1.35,9.2,ry=0.75,pitch=0.12,via=[["m0",{"d":7.6}]],**far)]),
P("zqface","close-up of her face with the makeup running down, very angry",[["water",0,-66,0,{"w":220,"d":120}],["yacht_bay",0,-2,0,{"z":-60}],
  G(0,0,0,[{"t":0,"pose":"stand","mood":"angry"}],runny=True),
  cam(0,0,1.45,3.0,to={"d":2.3},T=1.5,lin=True)],DK),
P("zqcabin","the windshield and then a cabin with air conditioning drop on the pink boat",bay()+[Y(**S1,glass=[["m0-.1",0],["m0+.2",1]],cabin=[["m1-.1",0],["m1+.25",1]]),
  H(-0.8,-2.1,0.2,[{"t":0,"pose":"point","mood":"happy"},{"t":"m1+.2","pose":"thumbs_up","mood":"smug"}],y=0.75),
  cam(1.2,0,2.2,9.4,ry=0.45,pitch=0.16,via=[["m1",{"d":8.6,"ry":0.3,"y":2.4}]],**far)]),
P("zqbags","she points and suitcase after suitcase falls into the boat until it is full",bay()+[Y(**S2,bags=[["m0-.4",0],["m1+.3",1]]),
  G(-1.25,-2.1,0.5,[{"t":0,"pose":"point","mood":"happy"},{"t":"m1","pose":"clap","mood":"happy"}],y=0.75),
  H(-0.35,-2.1,0,[{"t":0,"pose":"stand","mood":"shock"},{"t":"m1","pose":"facepalm","mood":"sad"}],y=0.75),
  cam(0.35,-0.4,2.3,9.8,ry=0.05,pitch=0.14,via=[["m1",{"d":8.8,"x":0.5}]],**far)]),
P("zqsleep","at night he sleeps in the bathtub under the open sky, a seagull on the edge, the boat full of suitcases",bay()+[Y(**S2,bags=1),
  H(-0.35,0.0,0.4,[{"t":0,"pose":"sit","mood":"sad"},{"t":"m0-.3","pose":"shiver","mood":"sad","seat":True}],y=0.62),["seagull",-1.5,-1.8,0.6,{"y":1.72}],["seagull",-0.8,-1.8,0.2,{"y":1.72}],
  cam(-0.1,0,1.2,5.6,via=[["m0",{"d":5.0}]],**far)]),
P("zqlong","the boat grows: a long white hull with golden portholes appears under the pink boat",bay(False)+[Y(**S2,ext=[["m0-.1",0],["m0+.35",1]]),
  H(2.75,0.55,0.4,[{"t":0,"pose":"think","mood":"happy","y":0.45},{"t":"m0-.1","pose":"cheer","mood":"happy","to":[4.6,0.4],"T":0.4,"y":1.5}],y=0.45),
  cam(1.0,0,2.9,16,ry=0.6,pitch=0.16,via=[["m0+.4",{"d":14.5,"ry":0.45}]],**far)]),
P("zqbed","the bedroom downstairs: a giant pink bed, a chandelier and portholes, she jumps for joy",[["bed_front",0,-1.6,0,{"c":"#ff7ab4","w":2.6}],["ocean_window",0,-2.98,0,{"w":2.6,"h":0.8,"y":2.55}],
  G(0.6,0.2,-0.2,[{"t":0,"pose":"jump","mood":"love"}]),H(-0.7,0.2,0.3,[{"t":0,"pose":"thumbs_up","mood":"smug"}]),
  cam(0,-0.4,1.35,6.6,to={"d":6.0},T=1.5,lin=True)],IN,wall="#ffd6e6",floor="#e8c8a0"),
P("zqcloset","a huge walk-in closet with rows of dresses, she spins, he carries suitcases",[["closet_rail",-1.3,-2.2,0,{"w":2.6}],["closet_rail",1.5,-2.2,0,{"w":2.6}],["closet_rail",0,-2.75,0,{"w":5.4,"y":2.9}],["suitcase_pile",1.7,-0.9,0,{"n":9}],
  G(0.35,0.2,0,[{"t":0,"pose":"spin","mood":"love"}]),H(-0.75,0.0,0.3,[{"t":0,"pose":"stand","mood":"tired" if False else "sad","prop":"suitcase"}]),
  cam(0,-0.5,1.5,7.2,to={"d":6.6},T=1.5,lin=True)],IN,wall="#fff0f6",floor="#d8a878"),
P("zqdinner","dinner on deck: he serves her a can of tuna on a fancy plate",deckbg()+[["table",0,0.35,0,{"w":1.5,"d":0.8,"h":0.75,"c":"#fff4f8"}],["tuna_can",0.1,0.4,0,{"y":0.77,"s":1.7,"plate":True}],["seat",0.62,-0.35,0,{"kind":"chair"}],
  G(0.62,-0.2,-0.25,[{"t":0,"pose":"sit","mood":"happy"},{"t":"m0","pose":"sit","mood":"disgust"}]),H(-0.62,-0.3,0.35,[{"t":0,"pose":"give","mood":"smug"},{"t":"m0","pose":"thumbs_up","mood":"happy"}]),
  cam(0,0,1.3,5.6,via=[["m0",{"y":1.0,"d":3.6}]],**far)],DK,time_of_day="sunset"),
P("zqtuna","under the water: the tuna can sinks slowly past the fish",[["undersea",0,0,0,{}],["tuna_can",0,0.4,0,{"y":2.7,"s":5.0,"sinks":0.55}] ,
  cam(0,0,2.1,5.2,to={"y":1.7,"d":4.6},T=1.6,lin=True)],UW),
P("zqresto","a restaurant with a red and white awning drops on the back of the boat",bay(False)+[Y(**S3,resto=[["m0-.1",0],["m0+.35",1]]),
  H(-0.4,1.2,0.2,[{"t":0,"pose":"point","mood":"happy"},{"t":"m0+.4","pose":"flex","mood":"smug"}],y=1.5),
  cam(-2.4,0,3.3,13.5,ry=-0.4,pitch=0.12,via=[["m0+.3",{"d":11.2,"x":-2.9,"ry":-0.25}]],**far)]),
P("zqchef","inside the restaurant: a chef with a white hat serves a lobster, she cries of happiness, he looks at the bill",deckbg()+[["table",0,0.35,0,{"w":1.7,"d":0.8,"h":0.75,"c":"#fff4f8"}],["lobster_plate",0,0.42,0,{"y":0.76,"s":0.72}],["seat",0.7,-0.35,0,{"kind":"chair"}],["seat",-0.7,-0.35,0,{"kind":"chair"}],
  A("marcus",0,-0.75,0,[{"t":0,"pose":"cross_arms","mood":"smug"},{"t":"m1","pose":"kiss","mood":"happy"}],hat="chef",tee=["#ffffff"] if False else None,y=0.0),
  G(0.72,-0.2,-0.25,[{"t":0,"pose":"sit","mood":"happy"},{"t":"m1","pose":"clap","mood":"love","seat":True}]),H(-0.72,-0.2,0.25,[{"t":0,"pose":"sit","mood":"happy"},{"t":"m1","pose":"sit","mood":"shock"}]),
  cam(0,-0.1,1.35,5.8,via=[["m1-.1",{"y":1.1,"d":4.0}]],**far)],DK,time_of_day="sunset"),
P("zqshark","under the water: she swims happily and a big shark comes from behind",[["undersea",0,0,0,{}],
  G(-0.5,0.2,0.6,[{"t":0,"pose":"hang","mood":"happy","rx":0.7},{"t":"m0","pose":"panic","mood":"scared","rx":0.1}],y=1.2,rx=0.7),
  ["shark",0,0,0,{}] if False else ["yt_shark",-0.2,-0.9,0,{"y":2.0,"s":1.25,"from":-4.5,"at":"m0-.5"}],
  cam(0,0,1.75,6.2,via=[["m0",{"d":5.6}]])],UW),
P("zqnever","back on deck, wet and wrapped in his arms, she points at the sea and yells never again, a fin goes by",deckbg()+[
  G(0.4,0.1,-0.2,[{"t":0,"pose":"scream","mood":"scared"},{"t":0.7,"pose":"cross_arms","mood":"angry"}]),H(-0.6,0.0,0.3,[{"t":0,"pose":"shrug","mood":"scared"}]),
  cam(0,0,1.4,5.2,to={"d":4.7},T=1.4,lin=True,**far)],DK),
P("zqpool","the boat becomes a superyacht: a navy and white hull appears and a glass pool with a waterfall lands on the roof",bay(False)+[Y(**S4,mega=[["m0-.3",0],["m0",1]],pool=[["m0-.05",0],["m0+.4",1]]),
  cam(-1.0,0,3.6,26,ry=-0.5,pitch=0.14,via=[["m0+.3",{"d":22,"x":-2.5,"y":4.0}]],**far)]),
P("zqbar","in the rooftop pool: she floats with a drink at the swim-up bar, the bartender shakes a cocktail, he is in the hot tub",[["water",0,-66,0,{"w":220,"d":120}],["yacht_bay",0,-2,0,{"z":-64,"boats":False}],["yt_pooltop",0,0,0,{}],
  A("tanya",0.35,-1.25,0,[{"t":0,"pose":"cheer","mood":"happy","prop":"cup"}]),
  G(0.7,0.35,-0.3,[{"t":0,"pose":"drink","mood":"happy","prop":"cup"},{"t":"m1","pose":"wave","mood":"love"}],y=-0.62),H(-0.75,0.5,0.3,[{"t":0,"pose":"stretch","mood":"happy","hat":"sunglasses"},{"t":"m1","pose":"stretch","mood":"smug"}],y=-0.62,hat="sunglasses"),
  cam(0,0,1.1,6.0,via=[["m1",{"d":5.3}]],**far)],DK),
P("zqsuper","the whole superyacht sails through the bay, the bathtub on the very top",bay(False)+[Y(**S5,spray=[[0,0.6],[0.4,1]]),
  cam(1.5,0,3.6,31,ry=0.75,pitch=0.12,via=[["m0-.2",{"d":25,"ry":0.5}],["m0+1.0",{"x":0.2,"y":4.9,"d":11,"ry":0.12,"pitch":0.2}]],**far),["cam_word",0,0,0,{"text":"SUPERYACHT","at":"m0","dur":1.6}]]),
P("zqjet","on the sun deck: he lies on a lounger with sunglasses, she says she also wants a jet ski",deckbg()+[["lounger",-0.75,-0.1,0.25,{}],
  H(-0.75,0.0,0.25,[{"t":0,"pose":"sit","mood":"happy"},{"t":"m0","pose":"sit","mood":"flat" if False else "bored"}],hat="sunglasses"),
  G(0.65,0.05,-0.25,[{"t":0,"pose":"talk","mood":"happy","voice":"girlfriend"},{"t":"m0","pose":"plead","mood":"love","voice":"girlfriend"}]),
  cam(0,0,1.3,5.4,to={"d":4.9},T=1.6,lin=True,**far)],DK),
P("zqgift","he hands her a bathroom sink with a bow and a rubber duck, she looks at it",deckbg()+[["gift_sink",0.02,0.5,0,{"y":1.02,"s":1.05}],
  H(-0.55,0.05,0.5,[{"t":0,"pose":"give","mood":"smug"}],hat="sunglasses",paw=[-0.3,1.0,0.45,1]),
  G(0.62,0.05,-0.45,[{"t":0,"pose":"stand","mood":"confused"},{"t":"m0","pose":"stand","mood":"angry"}]),
  cam(0,0.1,1.3,5.0,via=[["m0",{"d":4.2}]],**far)],DK),
]
for p in pl:
    p.pop("time_of_day",None)
places(pl)
g=lambda **k:[M(),M("girlfriend",0.8,pose="talk",**k)]
sc=[
S(1,"Your girlfriend wants a private yacht. You own a bathtub. So you bolt a motor on it.",[
  B("Your","zqwant",g(),head="SHE WANTS A YACHT",hi="YOU OWN A BATHTUB",marks=["bathtub"]),B("So you","zqtub",[M(pose="hammer",prop="hammer"),M("girlfriend",0.8,pose="stand")],marks=["motor"])],seen={"bathtub":"tub_yacht","motor":"tub_yacht"}),
S(2,"She steps in. It sinks.",[B("She","zqsink",g(),marks=["sinks"],snd=[["splash",0.9,0.7]]),B("It","zqunder",g(),hit=True)]),
S(3,"So you build a real hull around the bathtub. Leather seats. Two giant engines. You hit the gas. And one wave takes her whole face off.",[
  B("So you","zqhull",g(),marks=["hull","Leather","engines"]),B("You hit","zqgas",g(),marks=["wave"],snd=[["whoosh",0.1,0.6]]),B("takes","zqface",g(),hit=True)],figurative=["takes her whole face off"]),
S(4,"So you add a windshield. And a cabin with AC. Then she brings her luggage. All of it. You sleep outside, with the seagulls.",[
  B("So you","zqcabin",g(),marks=["windshield","cabin"]),B("Then she","zqbags",g(),marks=["luggage","All"]),B("You sleep","zqsleep",[M(pose="lie",mood="sad")],marks=["seagulls"],time_of_day="night")]),
S(5,"So you make the boat longer. Now there's a bedroom downstairs. And a closet bigger than your apartment.",[
  B("So you","zqlong",g(),marks=["longer"]),B("Now","zqbed",g()),B("And a","zqcloset",g())]),
S(6,"You make dinner. It's canned tuna. The tuna goes swimming.",[
  B("You make","zqdinner",g(),marks=["tuna"],time_of_day="sunset"),B("The tuna","zqtuna",g(),snd=[["splash",0.05,0.6]])],figurative=["swimming"]),
S(7,"So you open a restaurant on the back. With a real chef. And a lobster that costs more than the boat.",[
  B("So you","zqresto",g(),marks=["restaurant"]),B("With a","zqchef",g(),marks=["chef","lobster"],time_of_day="sunset")]),
S(8,"She goes for a swim. She meets a shark. She is never touching the ocean again.",[
  B("She goes","zqshark",g(),marks=["shark"]),B("She is","zqnever",[M(),M("girlfriend",0.8,pose="scream",mood="scared")])],figurative=["touching"]),
S(9,"So you put a pool on the roof. With a bar in it. And a hot tub. Your bathtub is now a superyacht.",[
  B("So you","zqpool",g(),marks=["pool"]),B("With a","zqbar",g(),marks=["bar","hot"]),B("Your","zqsuper",g(),marks=["superyacht"])]),
S(10,"She looks around and says, I also want a jet ski. You hand her the bathroom sink. Your turn, babe.",[
  B("She looks","zqjet",g(),marks=["jet"]),B("You hand","zqgift",[M(pose="give",mood="smug"),M("girlfriend",0.8)],marks=["Your"])],says=[{"who":"girlfriend","text":"I also want a jet ski."}],seen={"jet ski":"gift_sink","sink":"gift_sink"}),
]
EP("2026-12-31-bathtub-yacht-01-en","What If Your Girlfriend Wanted A Yacht And You Had A Bathtub?",sc,exp={"cast":"family"} if False else {},
   experiment="réplica del vídeo de la bañera que acaba en superyate (Luis, 29-12)",comment_hook="La bañera sigue arriba del todo del superyate; ¿construirá ella la moto de agua con el lavabo?")
