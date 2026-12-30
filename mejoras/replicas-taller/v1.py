from lib2 import *
OUT={"indoor":False,"dress":False,"life":False,"ground":"#4a4e5a","floor":"#4a4e5a","sky":["#1a2450","#4a4a80"],"horizon":"#4a4a80","walls":False,"fore":False}
DAY=dict(OUT,sky=["#ff9a7a","#ffd9b8"],horizon="#ffd9b8")
IN={"indoor":True,"dress":False,"windows":False,"walls":False}
def P(name,desc,props,base=OUT,**kw):
    d=dict(base); d.update(kw); d.update({"name":name,"desc":desc,"props":props}); return d
def H(x,z,ry,seq,**kw): kw.setdefault("state","drunk"); return A("hero",x,z,ry,seq,**kw)
def F(x,z,ry,seq,**kw):
    kw.setdefault("state","drunk")
    for q in seq or []: q.setdefault("prop","none")
    return A("gary",x,z,ry,seq,**kw)
ST=lambda i=0,**k: ["shop_street",0,0,0,dict({"night":True,"i":i},**k)]
far=dict(depth=90)
CROWN=dict(hat="crown")
pl=[
P("zpdrunk","a city street at night: he can barely stand, his best friend hangs from his shoulder singing",[ST(),
  H(-0.42,0.0,0.15,[{"t":0,"pose":"sneak","mood":"confused"},{"t":"m0","pose":"point","mood":"shock"}]),F(0.45,0.0,-0.2,[{"t":0,"pose":"dance","mood":"happy"},{"t":"m0+.2","pose":"fall","mood":"happy"}]),
  cam(0,0,1.35,6.6,via=[["m0",{"d":5.9}]],**far)]),
P("zplive","his best friend lies on the sidewalk, very comfortable: this is my house now",[["shop_street",0,0,1.5708,{"night":True,"i":1}],
  F(0,0.75,0,[{"t":0,"pose":"lie","mood":"love","voice":"secondary"}]),
  H(-0.85,0.35,1.45,[{"t":0,"pose":"facepalm","mood":"sad"},{"t":"m0","pose":"shrug","mood":"confused"}]),
  cam(0,-0.05,1.0,6.4,ry=1.5708,pitch=0.12,via=[["m0",{"d":5.6}]],**far)]),
P("zplift","he pulls his friend by the feet, he does not move one inch",[["shop_street",0,0,1.5708,{"night":True,"i":1}],
  F(0,0.0,0,[{"t":0,"pose":"lie","mood":"bored"}]),H(-0.05,0.85,3.0,[{"t":0,"pose":"pull","mood":"angry"}]),
  cam(0,-0.15,1.0,6.6,ry=1.5708,pitch=0.12,to={"d":5.9},T=1.6,lin=True,**far)]),
P("zpcart","he pushes his friend sitting in a shopping cart, his friend waves like a king with a crown",[ST(2),["wire_cart",0.45,0.7,0.35,{}],
  F(0.45,0.62,0.35,[{"t":0,"pose":"sit","mood":"confused"},{"t":"m0","pose":"cheer","mood":"smug","seat":True}],y=0.42,legs=False,**CROWN),
  H(-0.55,0.1,0.4,[{"t":0,"pose":"give","mood":"smug"},{"t":"m0","pose":"bow","mood":"happy"}]),
  cam(0.05,0.2,1.2,5.8,via=[["m0",{"d":5.2}]],**far)]),
P("zpshoe","he kneels to tie his shoe, behind him the cart with his friend starts to roll away",[ST(3),["wire_cart",0.75,-0.4,0.9,{"go":[2.6,0,0,1.5,"m0"],"roll":[["m0",0],["m0+.3",1]]}],
  F(0.75,-0.45,0.9,[{"t":0,"pose":"sit","mood":"happy"},{"t":"m0","pose":"wave","mood":"happy","to":[3.35,-0.45],"T":1.5,"seat":True}],y=0.42,legs=False,**CROWN),
  H(-0.5,0.45,0.35,[{"t":0,"pose":"kneel","mood":"happy"},{"t":"m0+.5","pose":"scream","mood":"shock"}]),
  cam(0,0.1,1.15,5.8,via=[["m0",{"d":5.2}]],**far)]),
P("zphill","the street is a hill: the cart flies down at full speed, sparks from the wheels, his hands up, a police car behind",[["run_world",0,0,0,{"kind":"town","dir":"front","v":17,"bare":1}],["wire_cart",0,0.3,0,{"roll":1}],
  F(0,0.22,0,[{"t":0,"pose":"cheer","mood":"happy","seat":True}],y=0.42,legs=False,**CROWN),
  ["police_car",-1.9,-3.2,0,{"go":[0,0,-9,2.2,"m0"]}],H(1.2,-7,0,[{"t":0,"pose":"run","mood":"scared"}]),
  cam(0,0,1.25,6.0,pitch=0.1,to={"d":5.2},T=2.0,lin=True,**far)]),
P("zpradar","he smiles for the speed camera: a yellow box flashes, sixty miles per hour",[["run_world",0,0,0,{"kind":"town","dir":"front","v":15,"bare":1}],["radar_box",0.68,-0.4,-0.2,{"at":0.45}],["wire_cart",-0.45,0.3,0.2,{"roll":1}],
  F(-0.45,0.22,0.2,[{"t":0,"pose":"thumbs_up","mood":"happy","seat":True}],y=0.42,legs=False,**CROWN),
  cam(0,0,1.55,5.8,pitch=0.05,to={"d":5.0},T=1.4,lin=True,**far)]),
P("zpshop","the empty cart in front of a kebab shop with lights, he runs in out of breath",[["kebab_front",0,-1.6,0,{}],["wire_cart",1.0,-0.2,-0.5,{}],
  H(-1.6,0.2,0.9,[{"t":0,"pose":"run","mood":"scared","to":[-0.35,0.2],"T":0.9},{"t":1.0,"pose":"recoil","mood":"confused"}]),
  cam(0,-0.6,1.75,9.6,to={"d":8.6},T=1.6,lin=True,**far)],ground="#b8aea0",floor="#b8aea0"),
P("zpwork","inside the kebab shop: his friend is behind the counter with a paper hat giving kebabs to everybody",[["kebab_inside",0,-0.6,0,{"gapx":0}],
  F(0,-0.95,0,[{"t":0,"pose":"cheer","mood":"happy"},{"t":"m0","pose":"give","mood":"love","prop":"taco"}],hat="chef",y=0.4),
  cam(0,-0.5,1.5,5.2,to={"d":4.6},T=1.6,lin=True)],IN,wall="#f4f4ee",floor="#d6483a"),
P("zphug","he hugs a customer very tight and says I love you, the line of people waits for a hug",[["kebab_inside",0,-1.2,0,{}],
  F(-0.28,0.1,0.7,[{"t":0,"pose":"hug","mood":"love","voice":"secondary"}],hat="chef"),A("otis",0.42,0.1,-0.8,[{"t":0,"pose":"stand","mood":"shock"}]),A("bernice",1.35,-0.15,-0.6,[{"t":0,"pose":"clap","mood":"love"}]),
  cam(0.1,0,1.4,4.8,to={"d":4.2},T=1.6,lin=True)],IN,wall="#f4f4ee",floor="#d6483a"),
P("zppay","at the counter: the cash register says two hundred kebabs, he hands over all his cash",[["kebab_inside",0,-0.9,0,{"bill":True,"bx":0.75,"rolls":9}],
  H(-0.55,0.15,0.6,[{"t":0,"pose":"recoil","mood":"shock"},{"t":0.8,"pose":"give","mood":"cry","prop":"cash"}]),
  cam(0,-0.2,1.35,4.9,to={"d":4.2},T=1.6,lin=True)],IN,wall="#f4f4ee",floor="#d6483a"),
P("zphorse","through the street at night: his friend gallops past on a police horse, a cop runs behind",[["run_world",0,0,0,{"kind":"town","dir":"side","v":6}],["pal_horse",-0.3,0,1.2,{}],
  F(-0.35,0,1.0,[{"t":0,"pose":"cheer","mood":"happy","seat":True}],y=1.12),A("cop",-1.35,0.9,1.2,[{"t":0,"pose":"run","mood":"angry"}]),
  cam(0.2,0,1.6,8.6,to={"d":8.0},T=1.5,lin=True,**far)]),
P("zpleash","he asks a big dog for its leash, the dog looks at him, the owner is confused",[ST(3),["big_dog",0.45,0.25,-0.4,{}],["red_leash",0,0,0,{"hold":"hero","a":[-0.35,1.05,0.4],"b":[0.35,0.75,0.45],"slack":0.25}],
  A("grandma",1.25,-0.3,-0.4,[{"t":0,"pose":"stand","mood":"confused"}]),H(-0.7,0.15,0.6,[{"t":0,"pose":"plead","mood":"happy"},{"t":"m0","pose":"grab","mood":"smug"}]),
  cam(0,0,1.2,5.8,to={"d":5.2},T=1.6,lin=True,**far)]),
P("zpbeach","his friend on a red leash with sunglasses says let's go to the beach, he holds the other end proud",[ST(4),["red_leash",0,0,0,{"hold":"hero","collar":"gary","a":[-0.5,1.0,0.3],"b":[0.42,1.12,0.25],"slack":[["m0",0.35],["m0+.3",0.05]]}],
  H(-0.75,0,0.4,[{"t":0,"pose":"thumbs_up","mood":"smug"},{"t":"m0+.6","pose":"recoil","mood":"shock"}]),F(0.6,0.05,-0.1,[{"t":0,"pose":"point","mood":"love","voice":"secondary"},{"t":"m0+.55","pose":"run","mood":"happy","to":[2.8,0.05],"T":0.9}],hat="sunglasses"),
  cam(0,0,1.3,5.6,to={"d":5.0},T=1.8,lin=True,**far)]),
P("zprun","his friend runs, the leash goes tight and he flies behind him off his feet",[ST(4),["red_leash",0,0,0,{"hold":"hero","collar":"gary","a":[[0,[-0.5,1.0,0.3]],[0.5,[-0.2,0.8,0.35]]],"b":[[0,[0.5,1.12,0.25]],[0.6,[1.1,1.12,0.25]]],"slack":[[0,0.3],[0.25,0.02]]}],
  F(0.6,0.05,1.1,[{"t":0,"pose":"run","mood":"happy","to":[1.35,0.05],"T":0.7}],hat="sunglasses"),H(-1.2,0.2,0.75,[{"t":0,"pose":"hang","mood":"shock","to":[-0.85,0.2],"T":0.8}],rx=0.8,y=0.3),
  cam(0.1,0,1.2,6.2,to={"d":5.8},T=1.0,lin=True,**far)]),
P("zppark","in the park: his friend runs, the tight leash drags him through the grass on his belly",[["run_world",0,0,0,{"kind":"field","dir":"side","v":7}],["red_leash",0,0,0,{"hold":"hero","collar":"gary","a":[-0.1,0.62,0.35],"b":[0.75,1.1,0.2],"slack":0.02}],
  F(0.85,0.1,1.1,[{"t":0,"pose":"run","mood":"happy"}],hat="sunglasses"),H(-1.15,0.35,0.75,[{"t":0,"pose":"hang","mood":"scared"}],rx=0.8,y=0.3),
  cam(-0.1,0,1.15,7.4,to={"d":6.9},T=1.2,lin=True,**far)],DAY,ground="#7cc95a",floor="#7cc95a"),
P("zpwed","a wedding: his friend runs through the arch, he flies behind on the leash with cake on his face, the bride screams",[["wedding_arch",0,-1.4,0,{}],["bday_cake",1.35,-0.7,0,{}] if False else ["plant",1.7,-1.6,0,{}],["red_leash",0,0,0,{"hold":"hero","collar":"gary","a":[-0.45,0.8,0.55],"b":[0.75,1.1,0.5],"slack":0.02}],
  A("sister",-0.45,-1.0,0.2,[{"t":0,"pose":"scream","mood":"shock"}],dress={"top":"#ffffff","bottom":"#ffffff"}),A("dad",0.45,-1.0,-0.2,[{"t":0,"pose":"recoil","mood":"shock"}],dress={"hood":"#1d2438"}),
  F(0.95,0.4,1.1,[{"t":0,"pose":"run","mood":"happy","to":[1.25,0.4],"T":1.3}],hat="sunglasses"),H(-1.7,0.6,0.75,[{"t":0,"pose":"hang","mood":"scared","to":[-1.1,0.6],"T":1.3}],rx=0.8,y=0.35),
  cam(-0.12,0,1.3,7.4,to={"d":6.8},T=1.2,lin=True,**far)],DAY,ground="#7cc95a",floor="#7cc95a"),
P("zpsec","airport security: he comes out of the x-ray machine on the belt, tied to the leash, the guard waves him through",[["wall_art",0,-3.02,0,{"items":[["hang",0,3.62,1.9,0.72,0,{"t":"SECURITY"}]]}],["xray_lane",0,-0.45,0,{"run":True,"tunnel":True,"tx":0.58,"alarm":True}],["red_leash",0,0,0,{"hold":"hero","side":-1,"a":[-0.1,1.2,-0.1],"b":[-1.7,1.2,0.2],"slack":0.05}],
  H(1.3,-0.35,-0.75,[{"t":0,"pose":"hang","mood":"scared","to":[0.7,-0.35],"T":1.3}],rx=0.75,y=0.95),A("cop",1.0,-1.3,-0.3,[{"t":0,"pose":"recoil","mood":"shock"}]),
  cam(0,-0.4,1.4,6.2,to={"d":5.6},T=1.4,lin=True)],IN,wall="#c4d6e6",floor="#9aa6b4"),
P("zpplane","inside the plane: he sits between two passengers and closes his eyes, finally",[["seat_row",0,0,0,{"row":14}],
  H(0,0,0,[{"t":0,"pose":"sit","mood":"sad"},{"t":"m0","pose":"sit","mood":"bored"}],y=-0.02),A("grandma",-0.82,0,0.1,[{"t":0,"pose":"sit","mood":"happy"}],y=-0.02),A("marcus",0.82,0,-0.1,[{"t":0,"pose":"sit","mood":"neutral"}],y=-0.02),
  cam(0,0,1.3,5.2,via=[["m0",{"d":3.6}]])],IN,wall="#e9edf2",floor="#5a6a8a"),
P("zpcapt","the cockpit: his friend flies the plane with a captain hat and sunglasses and talks on the radio",[["pilot_deck",0,0,0,{}],
  F(-0.1,-0.25,0,[{"t":0,"pose":"wave","mood":"love","voice":"secondary","seat":True}],y=0.42,legs=False,hat="captain"),
  cam(0,0,1.45,4.6,to={"d":3.9},T=1.8,lin=True)],IN,wall="#dfe5ec",floor="#5a6a8a"),
P("zpwake","the plane seats: he wakes up and screams, the passengers look at each other",[["wall_art",0,-3.02,0,{"items":[["clock",0,6,0.4,0.4]]}],["seat_row",0,0,0,{"row":14}],
  H(0,0,0,[{"t":0,"pose":"sit","mood":"shock"},{"t":"m0-.1","pose":"scream","mood":"scared","seat":True}],y=-0.02),A("grandma",-0.82,0,0.3,[{"t":0,"pose":"sit","mood":"scared"}],y=-0.02),A("marcus",0.82,0,-0.3,[{"t":0,"pose":"sit","mood":"shock"}],y=-0.02),
  cam(0,0,1.4,4.0,to={"d":3.1},T=1.2,lin=True)],IN,wall="#e9edf2",floor="#5a6a8a"),
P("zpmap","the cockpit: his friend looks at a beach map upside down and scratches his head",[["pilot_deck",0,0,0,{"map":True}],
  F(-0.1,-0.25,0.2,[{"t":0,"pose":"think","mood":"confused","seat":True},{"t":"m0","pose":"point","mood":"happy","seat":True}],y=0.42,legs=False,hat="captain"),
  cam(0.25,0,1.45,4.6,to={"d":4.1},T=1.8,lin=True)],IN,wall="#dfe5ec",floor="#5a6a8a"),
P("zpland","his own street at dawn: a huge jet comes down from the sky and stops exactly between two parked cars, the neighbors watch",[["shop_street",0,-14,0,{"shops":["DELI","HOMES","HOMES","BOOKS","PIZZA"]}],["parked_jet",0,-3,0,{"land":[[0.1,0],["m0",1]]}],["car",-4.0,-3.2,0,{"c":"#d6303a"}],["car",4.0,-3.2,0,{"c":"#3f7ad0"}],
  A("grandma",-1.5,2.6,2.8,[{"t":0,"pose":"point","mood":"shock"},{"t":"m1","pose":"clap","mood":"happy"}]),A("otis",1.5,2.6,-2.8,[{"t":0,"pose":"recoil","mood":"shock"},{"t":"m1","pose":"thumbs_up","mood":"happy"}]),
  cam(0,-3,2.6,15,pitch=0.06,via=[["m0",{"d":14}],["m1",{"d":13}]],depth=110)],DAY),
P("zpbed","the bedroom: he throws his friend in bed, a bucket next to it, then he falls on the floor",[["bed_front",0.3,-1.3,0,{"c":"#c0483a","w":1.8,"cast":[["gary",0,"stretch","bored"]],"sy":0.12}],["sick_bucket",0.95,0.35,0,{}],
  ["wall_art",0,-3.02,0,{"items":[["poster",-1.2,2.7,0.7,0.9,0,{"t":"BEACH","head":"#f08a2a"}]]}],
  H(-0.75,0.35,0.5,[{"t":0,"pose":"point","mood":"sad"},{"t":"m0-.2","pose":"fall","mood":"cry"},{"t":"m0+.6","pose":"lie","mood":"cry"}]),
  cam(-0.1,-0.2,1.25,6.2,via=[["m0",{"x":-0.25,"y":1.0,"d":5.6}]])],IN,wall="#c8d8b8",floor="#b8854a"),
P("zpeggs","the kitchen in the morning: his friend cooks eggs, fresh as a rose, with an apron",[["kitchen_run",0,-2.4,0,{"w":4.4,"c":"#5fc0b8"}],["table",0,0.45,0,{"w":1.8,"d":0.8,"h":0.75}],["mug",-0.5,0.5,0,{"y":0.75}] if False else ["plant",1.8,-1.9,0,{}],
  F(0.1,-0.45,0,[{"t":0,"pose":"stand","mood":"happy","prop":"pan"},{"t":"m0","pose":"flex","mood":"happy"}],state="sober"),
  cam(0,-0.4,1.4,5.4,to={"d":4.8},T=1.8,lin=True)],IN,wall="#fff2d8",floor="#c89058"),
P("zpdead","he sits at the kitchen table destroyed, green face, a chalk line look, his friend pats him: good thing I brought you home",[["kitchen_run",0,-2.4,0,{"w":4.4,"c":"#5fc0b8"}],["table",0,0.45,0,{"w":1.8,"d":0.8,"h":0.75}],["seat",-0.55,-0.3,0,{"kind":"chair"}],
  H(-0.55,-0.15,0.1,[{"t":0,"pose":"sit","mood":"sad"},{"t":"m1","pose":"sit","mood":"shock"}],state="hungover"),
  F(0.6,-0.2,-0.4,[{"t":0,"pose":"stand","mood":"neutral"},{"t":"m0","pose":"talk","mood":"smug","voice":"secondary"}],state="sober"),
  cam(0,-0.1,1.35,5.0,via=[["m0",{"d":4.4}],["m1",{"d":4.0}]])],IN,wall="#fff2d8",floor="#c89058"),
P("zpgood","close on the two at the table: his friend pats his own chest, he stares into the void with a spoon",[["kitchen_run",0,-2.4,0,{"w":4.4,"c":"#5fc0b8"}],["table",0,0.45,0,{"w":1.8,"d":0.8,"h":0.75}],["seat",-0.55,-0.3,0,{"kind":"chair"}],
  H(-0.55,-0.15,0,[{"t":0,"pose":"sit","mood":"shock","glance":"cam"}],state="hungover"),F(0.55,-0.2,-0.3,[{"t":0,"pose":"thumbs_up","mood":"love","voice":"secondary"}],state="sober"),
  cam(-0.1,-0.1,1.4,4.0,to={"d":3.3},T=1.8,lin=True)],IN,wall="#fff2d8",floor="#c89058"),
P("zphero","the kitchen full of people clapping for his friend: the cop, the bride, the grandma, the horse in the window, he looks at the camera with a fried egg face",[["kitchen_run",0,-2.8,0,{"w":4.8,"c":"#5fc0b8"}],
  F(0.45,-0.2,-0.1,[{"t":0,"pose":"flex","mood":"smug"}],state="sober"),H(-0.55,0.1,0,[{"t":0,"pose":"cross_arms","mood":"angry"},{"t":"m0","pose":"facepalm","mood":"sad"}],state="hungover"),
  A("cop",-1.2,-1.3,0.2,[{"t":0,"pose":"clap","mood":"happy"}]),A("sister",-0.35,-1.6,0.1,[{"t":0,"pose":"cheer","mood":"love"}],dress={"top":"#ffffff","bottom":"#ffffff"}),A("grandma",1.25,-1.2,-0.2,[{"t":0,"pose":"clap","mood":"happy"}]),A("otis",0.6,-1.75,0,[{"t":0,"pose":"cheer","mood":"love"}],hat="chef"),
  cam(0,-0.4,1.5,6.4,to={"d":5.6},T=2.0,lin=True)],IN,wall="#fff2d8",floor="#c89058"),
]
places(pl)
G2=lambda **k:[M(state="drunk"),M("secondary",0.8,pose=k.pop("pose","talk"),**k)]
N=dict(time_of_day="night"); D=dict(time_of_day="sunset")
sc=[
S(1,"You're drunk. Your best friend is so much worse.",[
  B("You're","zpdrunk",[M(pose="walk",mood="confused"),M("secondary",0.8,pose="fall",mood="happy")],head="YOU'RE DRUNK",hi="HE'S WORSE",marks=["friend"],**N)]),
S(2,"He lies down on the sidewalk. He says, this is my house now. He weighs more than a ^damn piano.",[
  B("He lies","zplive",G2(pose="lie"),marks=["house"],**N),B("He weighs","zplift",[M(pose="pull",mood="angry"),M("secondary",0.8,pose="sit")],marks=["damn"],**N)],says=[{"who":"secondary","text":"this is my house now."}],seen={"piano":"gary"},figurative=["weighs"]),
S(3,"So you put him in a shopping cart. He's a king. You stop to tie your shoe. One second. ^Shit. This street is a hill.",[
  B("So you","zpcart",G2(),marks=["king"],**N),B("You stop","zpshoe",[M(pose="kneel"),M("secondary",0.8,pose="sit")],marks=["second"],**N)]),
S(4,"He flies past a cop at sixty. Hands up. He even smiles for the speed camera.",[
  B("He flies","zphill",G2(pose="cheer"),marks=["sixty"],snd=[["siren",0.5,0.4]],**N),B("He even","zpradar",G2(pose="thumbs_up"),hit=True,**N)],figurative=["flies"]),
S(5,"You find the cart outside a kebab shop. He works there now, and everybody eats free.",[
  B("You find","zpshop",[M(pose="run",mood="scared")],**N),B("He works","zpwork",G2(pose="give"),marks=["everybody"])],figurative=["eats","everybody eats free"]),
S(6,"He hugs every single customer. I ^fucking love you, man.",[B("He hugs","zphug",G2(pose="hug",mood="love"),marks=["love"])],says=[{"who":"secondary","text":"I ^fucking love you, man."}]),
S(7,"You pay for two hundred kebabs. And he's on a police horse.",[
  B("You pay","zppay",[M(pose="give",prop="cash",mood="cry")]),B("And he's","zphorse",G2(pose="cheer"),hit=True,**N)]),
S(8,"So you borrow a leash from a dog. He says, let's go to the beach! And he runs.",[
  B("So you","zpleash",[M(pose="plead"),M("dog",0.8)],marks=["leash"],**N),B("He says","zpbeach",G2(),**N),B("And he","zprun",G2(pose="run"),hit=True,**N)],says=[{"who":"secondary","text":"let's go to the beach!"}]),
S(9,"The leash works great. That's the problem. Through somebody's wedding. Through airport security.",[
  B("The leash","zppark",G2(pose="run"),marks=["problem"],**D),B("Through somebody's","zpwed",G2(pose="run"),shows="wedding",**D),B("Through airport","zpsec",[M(pose="scream",mood="scared"),M("cop",0.8)])]),
S(10,"Finally, a seat. You close your eyes. This is your captain speaking. I love you guys. ^Holy ^shit. He's flying the plane.",[
  B("Finally","zpplane",[M(pose="sit")],marks=["close"]),B("This is","zpcapt",G2(pose="wave"),marks=["love"]),B("Holy","zpwake",[M(pose="scream",mood="scared")],marks=["flying"])],says=[{"who":"secondary","text":"This is your captain speaking. I love you guys."}]),
S(11,"He can't find the beach. But drunk men always find home. So he parks the jet on your street. Between two cars. Perfectly.",[
  B("He can't","zpmap",G2(pose="think"),marks=["home"]),B("So he","zpland",G2(),marks=["street","Perfectly"],**D)]),
S(12,"You put him to bed. Shoes off. Bucket ready. And you pass out on the floor.",[
  B("You put","zpbed",[M(pose="lie",mood="cry"),M("secondary",0.8,pose="sleep")],marks=["pass"],**N)]),
S(13,"Next morning, he's making eggs. He feels amazing. You look like a crime scene. He says, man, you were so drunk. Good thing I brought you home.",[
  B("Next","zpeggs",G2(prop="pan"),marks=["amazing"]),B("You look","zpdead",G2(),marks=["man"]),B("Good","zpgood",G2(),hit=True)],says=[{"who":"secondary","text":"man, you were so drunk. Good thing I brought you home."}]),
S(14,"You saved his life. And he's telling everybody he saved yours.",[B("You saved","zphero",G2(pose="flex"),marks=["everybody"])]),
]
EP("2027-01-02-drunk-best-friend-01-en","What If Your Best Friend Was Even Drunker Than You?",sc,exp={"cast":"secondary"},
   experiment="réplica del vídeo del amigo borracho que acaba pilotando un avión (Luis, 29-12)",comment_hook="Él cuenta que te salvó la vida; ¿quién salvó a quién? Etiqueta a ese amigo")
