from lib2 import *
CR={"indoor":True,"dress":False,"wall":"#caa57a","floor":"#7a4a30","windows":False,"walls":False}
OUT={"indoor":False,"dress":False,"life":False,"ground":"#6b7180","floor":"#6b7180","sky":["#4fa8ee","#cfeaff"],"horizon":"#cfeaff","walls":False,"fore":False}
def P(name,desc,props,base=CR,**kw):
    d=dict(base); d.update(kw); d.update({"name":name,"desc":desc,"props":props}); return d
SEAL=["wall_art",0,-3.02,0,{"items":[["flags",-1.15,3.0,0.7,1.0],["poster",0,3.2,0.9,0.9,0,{"t":"COUNTY|COURT","head":"#1d3a6a"}],["flags",1.15,3.0,0.7,1.0]]}]
def seal(z=-3.02,x=0,y=3.2): return ["court_wall",x,z-0.02,0,{"top":y-0.42}]
LO=lambda y=2.62: seal(y=y)
def judge(seq,z=-1.75): return [["judge_bench",0,z,0,{"w":2.7}],A("judge",0,z-0.23,0,seq,y=0.72,lead=0.5)]
JUR=["otis","bernice","marcus","odessa"]
def jury(z,seqs,xs=(-1.05,-0.35,0.35,1.05)): return [["jury_box",0,z,0,{"w":3.0}]]+[A(JUR[i],xs[i],z-0.5,0,seqs[i] if isinstance(seqs,list) and isinstance(seqs[0],list) else seqs,y=0.34) for i in range(4)]
GARY={"suit":True}
def gary(x,z,ry,seq,**kw): return A("gary",x,z,ry,seq,**GARY,**kw)
TABLE=lambda x=0,w=1.9,t="DEFENSE": [["table",x,0.35,0,{"w":w,"d":0.7,"h":0.75,"c":"#8a5a30"}],["name_plate",x-0.0,0.6,0,{"y":0.75,"text":t,"s":1.0}]]

pl=[
P("gzhall","courthouse hallway: he is cooked, looking for the bathroom, and pushes the door of courtroom 4",[
  ["door",0.55,-2.95,0,{"c":"#7a4a2a"}],["door",-0.85,-2.95,0,{"c":"#7a4a2a"}],
  ["wall_art",0,-2.84,0,{"items":[["poster",0.55,1.78,0.72,0.34,0,{"t":"COURTROOM 4","head":"#1d3a6a"}],["poster",-0.85,1.78,0.72,0.34,0,{"t":"NOT A|BATHROOM","head":"#8a2a2a"}]]}],
  ["bench",-1.6,-2.4,0,{}],["plant",1.55,-2.5,0,{}],
  A("hero",-0.35,-0.5,0.3,[{"t":0,"pose":"sneak","mood":"confused","glance":"right"},{"t":"m0-0.2","pose":"walk","mood":"happy","to":[0.4,-2.0],"T":0.9,"ry":2.6},{"t":"m0+0.7","pose":"open_door","mood":"happy","ry":2.9}],state="stoned"),
  cam(0,-1.0,1.5,6.6,via=[["m0",{"d":6.0,"x":0.2}]])],wall="#d8cdb8",floor="#8a8f9a"),
P("gzenter","the courtroom seen from the bench: he stands in the aisle and everybody in the pews stands up",[
  ["pew",-1.2,-0.3,0,{"w":1.5}],["pew",1.2,-0.3,0,{"w":1.5}],["pew",-1.2,-1.7,0,{"w":1.5}],["pew",1.2,-1.7,0,{"w":1.5}],["door",0,-2.95,0,{"c":"#7a4a2a"}],
  ["wall_art",0,-3.02,0,{"items":[["poster",0,3.05,0.95,0.6,0,{"t":"COURTROOM 4","head":"#1d3a6a"}],["clock",1.3,3.1,0.6,0.6],["flags",-1.3,3.0,0.7,1.0]]}],
  A("otis",-1.2,-0.12,0.15,[{"t":0,"pose":"sit","mood":"bored"},{"t":"m0","pose":"stand","mood":"neutral","y":0}]),A("bernice",1.2,-0.12,-0.15,[{"t":0,"pose":"sit","mood":"bored"},{"t":"m0+0.1","pose":"stand","mood":"neutral"}]),
  A("marcus",-1.0,-1.52,0.1,[{"t":0,"pose":"sit","mood":"neutral"},{"t":"m0+0.18","pose":"stand","mood":"neutral"}]),A("tanya",1.0,-1.52,-0.1,[{"t":0,"pose":"sit","mood":"neutral"},{"t":"m0+0.05","pose":"stand","mood":"neutral"}]),
  A("hero",0,-2.3,0,[{"t":0,"pose":"walk","mood":"happy","to":[0,0.5],"T":1.1},{"t":"m0","pose":"stand","mood":"shock","glance":"left"},{"t":"m0+0.6","pose":"wave","mood":"happy"}]),
  cam(0,-0.3,1.3,7.6,via=[["m0+0.4",{"d":7.0}]])]),
P("gzsit","he walks to the defense table and sits in the lawyer's chair, very pleased",TABLE()+[LO(),
  ["seat",-0.0,-0.5,0,{"kind":"office"}],
  A("hero",-1.5,-0.3,1.3,[{"t":0,"pose":"walk","mood":"happy","to":[0,-0.3],"T":0.9,"ry":0.9},{"t":0.95,"pose":"sit","mood":"smug","ry":0},{"t":"m0","pose":"sit","mood":"happy","glance":"cam"}]),
  cam(0,-0.2,1.2,5.4,via=[["m0",{"d":4.6}]])]),
P("gzjudge","the judge at his bench asks if the defense is ready",judge([{"t":0,"pose":"point","mood":"neutral","voice":"boss"}])+[seal(-3.0),["gavel_snap",0.8,-1.5,0,{"y":1.47,"bang":[-9]}],
  cam(0,-1.75,1.98,4.6,to={"d":4.2},T=1.6,lin=True)]),
P("gzready","close on him in the lawyer's chair: thumbs up, then he has no idea what a defense is",TABLE()+[LO(),["seat",0,-0.5,0,{"kind":"office"}],
  A("hero",0,-0.3,0,[{"t":0,"pose":"sit","mood":"smug","voice":"main"},{"t":0.25,"pose":"thumbs_up","mood":"smug","voice":"main"}]),
  cam(0,-0.2,1.32,4.3,to={"d":3.8},T=1.4,lin=True)]),
P("gzidea","same chair: he has no idea what a defense is, a thought cloud over his head",TABLE()+[LO(),["seat",0,-0.5,0,{"kind":"office"}],
  A("hero",0,-0.3,0,[{"t":0,"pose":"think","mood":"confused"}]),
  ["thought_cloud",0.1,-0.5,0,{"y":2.2,"w":1.15,"words":["DEFENSE?","THE FENCE?","DE-FENCE?"],"T":0.5,"from":[-0.3,-0.4]}],
  cam(0,-0.2,1.6,4.7,to={"d":4.4},T=1.4,lin=True)]),
P("gzclient","the defense table: next to him stands his client, a goose with a tie",TABLE(0,2.3)+[LO(),["seat",-0.6,-0.5,0,{"kind":"office"}],["seat",0.6,-0.55,0,{"kind":"chair"}],
  A("hero",-0.6,-0.3,0,[{"t":0,"pose":"sit","mood":"happy"},{"t":"m0-0.1","pose":"sit","mood":"shock","glance":"right"}]),
  ["court_goose",0.6,-0.5,0,{"y":0.46,"s":0.95,"look":[["m0",0],["m0+0.3",-0.5],["m1",-0.5],["m1+0.2",0]]}],
  cam(-0.6,-0.3,1.3,4.0,via=[["m0-0.15",{"x":-0.6,"d":4.0}],["m0+0.2",{"x":0.6,"y":1.5,"d":4.0}],["m1-0.15",{"x":0.6,"y":1.5,"d":4.0}],["m1+0.15",{"x":0.6,"y":1.3,"d":2.9}]])]),
P("gzvideo","the courtroom tv plays the bank camera: a goose with a mask robbing a bank",[seal(),["heist_screen",0,-0.6,0,{"zoom":"m3+0.5"}],
  gary(-0.95,-0.2,0.6,[{"t":0,"pose":"point","mood":"smug"}]),
  cam(0,-0.6,1.5,5.6,via=[["m1",{"d":5.6,"x":0}],["m1+0.3",{"d":4.6}],["m3",{"d":4.2}],["m3+0.8",{"d":3.6}]])]),
P("gzstare","close-up of the goose staring straight at the camera",[LO(),["court_goose",0,0,0,{"s":1.0,"eye":1.25}],
  cam(0,0,1.22,3.4,to={"d":2.3},T=1.5,lin=True)]),
P("gzpros","the other lawyer, in a suit, points and yells",TABLE(0,1.9,"THE PEOPLE")+[LO(),
  gary(0,-0.35,0,[{"t":0,"pose":"scream","mood":"angry","voice":"secondary"},{"t":0.45,"pose":"point","mood":"angry","voice":"secondary"}]),
  cam(0,-0.3,1.4,4.6,to={"d":4.1},T=1.2,lin=True)]),
P("gzobj","he jumps up behind the defense table and points: objection, the goose next to him",TABLE(0,2.3)+[LO(),["seat",0.75,-0.55,0,{"kind":"chair"}],
  A("hero",-0.35,-0.35,0,[{"t":0,"pose":"jump","mood":"angry"},{"t":"m0","pose":"point","mood":"angry","voice":"main"}]),
  ["court_goose",0.75,-0.5,0,{"y":0.46,"s":0.95,"look":-0.45}],
  cam(0.1,-0.3,1.5,5.2),["cam_word",0,0,0,{"text":"OBJECTION!","at":"m0","dur":1.1}]]),
P("gzgrounds","the judge leans over his bench and asks on what grounds",judge([{"t":0,"pose":"think","mood":"confused","voice":"boss"}])+[seal(-3.0),["gavel_snap",0.8,-1.5,0,{"y":1.47,"bang":[-9]}],
  cam(0,-1.75,1.98,4.3,to={"d":4.0},T=1.4,lin=True)]),
P("gzvibe","close on him: he thinks, then he says bad energy, very sure",[LO(),
  A("hero",0,0,0,[{"t":0,"pose":"think","mood":"confused"},{"t":"m0-0.1","pose":"shrug","mood":"smug","voice":"main"}]),
  cam(0,0,1.42,3.6,via=[["m0",{"d":3.1}]])]),
P("gzgasp","the jury box: the four jurors gasp",jury(-0.5,[[{"t":0,"pose":"stand","mood":"neutral"},{"t":0.2+0.06*i,"pose":"recoil","mood":"shock"}] for i in range(4)])+[seal(),
  cam(0,-0.8,1.4,7.6,to={"d":7.1},T=1.2,lin=True)]),
P("gzallow","the judge shrugs and allows it",judge([{"t":0,"pose":"shrug","mood":"bored","voice":"boss"},{"t":0.9,"pose":"thumbs_up","mood":"bored","voice":"boss"}])+[seal(-3.0),["gavel_snap",0.8,-1.5,0,{"y":1.47,"bang":[-9]}],
  cam(0,-1.75,1.98,4.3,to={"d":4.0},T=1.4,lin=True)]),
P("gzpace","he paces up and down in front of the jury like a real lawyer",jury(-1.7,[{"t":0,"pose":"stand","mood":"neutral"}])+[seal(),
  A("hero",-0.95,0.2,0,[{"t":0,"pose":"walk","mood":"smug","to":[0.95,0.2],"T":1.3,"ry":-0.55},{"t":1.35,"pose":"walk","mood":"smug","to":[-0.9,0.2],"T":1.3,"ry":-0.55},{"t":2.7,"pose":"walk","mood":"smug","to":[0.9,0.2],"T":1.3,"ry":-0.55}]),
  cam(0,-0.4,1.35,7.4)]),
P("gzlean","he leans on a table that is not there and goes down",jury(-1.7,[[{"t":0,"pose":"stand","mood":"neutral"},{"t":"m0+0.3","pose":"recoil","mood":"shock"}]]*4)+[seal(),
  A("hero",-0.1,0.2,0,[{"t":0,"pose":"cross_arms","mood":"smug","rz":-0.2},{"t":"m0-0.25","pose":"fall","mood":"shock"},{"t":"m0+0.6","pose":"lie","mood":"shock"}]),
  cam(0.1,-0.1,1.15,6.2,via=[["m0",{"y":0.8,"d":5.6}]])]),
P("gzfloor","he gives the speech lying on the floor, the jury leans over to look",[
  ["jury_box",-1.7,-0.5,1.5708,{"w":3.0}]]+[A(JUR[i],-2.2,-0.5+[1.05,0.35,-0.35,-1.05][i],1.5708,[{"t":0,"pose":"stand","mood":"confused","glance":"down"}],y=0.34) for i in range(4)]+[
  ["court_wall",-3.9,-0.5,1.5708,{}],
  A("hero",0,0.35,0,[{"t":0,"pose":"lie","mood":"smug","voice":"main"}]),
  cam(0,-0.5,0.75,5.6,ry=1.5708,pitch=0.16,via=[["m0",{"d":5.1,"y":0.65}]])]),
P("gzlow","close on his face on the floor, very serious, one finger up, the feet of the jury box behind",[
  ["jury_box",-1.9,0.0,1.5708,{"w":4.4}],["court_wall",-3.9,0,1.5708,{}],A("hero",0,-0.6,0,[{"t":0,"pose":"lie","mood":"love","voice":"main"}]),
  cam(0,-1.35,0.5,3.6,ry=1.5708,pitch=0.12,to={"d":2.9},T=1.8,lin=True)]),
P("gzcry","the jury is crying their eyes out",jury(-0.5,[[{"t":0,"pose":"cover" if i%2 else "plead","mood":"cry"}] for i in range(4)])+[seal(),
  cam(0,-0.8,1.45,6.6,to={"d":6.0},T=1.2,lin=True)]),
P("gzshoe","a grandma in the public throws her shoe and it hits the other lawyer",fore=False,props=[seal(),["pew",-1.0,-0.9,0,{"w":1.4}],["pew",1.0,-0.9,0,{"w":1.4}],
  A("grandma",-0.9,0.1,0.9,[{"t":0,"pose":"stand","mood":"angry"},{"t":"m0-0.35","pose":"throw","mood":"angry","prop":None}]),
  ["fly_shoe",0,0.15,0,{"from":[-0.7,1.75,0],"to":[0.92,1.62,0.05],"at":"m0","T":0.42,"arc":0.5,"stay":False}],
  gary(1.0,0.1,-0.5,[{"t":0,"pose":"stand","mood":"smug"},{"t":"m0+0.4","pose":"recoil","mood":"shock"}]),
  cam(0.05,0.1,1.3,6.3)]),
P("gzbread","the witness stand: his first witness is a loaf of bread, he questions it",[LO(),["witness_stand",0.55,-0.4,0,{}],["bread_loaf",0.55,-0.02,0,{"y":1.08}],
  A("hero",-0.65,0.15,0.7,[{"t":0,"pose":"point","mood":"smug"},{"t":"m0-0.1","pose":"plead","mood":"happy","voice":"main"}]),
  cam(0,-0.1,1.3,5.6,via=[["m0",{"d":5.0}]])]),
P("gzquiet","close-up of the loaf of bread on the witness stand: it says nothing",[LO(2.2),["witness_stand",0,-0.4,0,{}],["bread_loaf",0,-0.02,0,{"y":1.08}],
  cam(0,0,1.22,3.0,to={"d":1.9},T=2.2,lin=True)]),
P("gzeat","the goose stretches his neck and eats the witness",[LO(),["witness_stand",0.55,-0.4,0,{}],["bread_loaf",0.55,-0.02,0,{"y":1.08,"gone":"m0+0.2"}],
  ["court_goose",-0.42,0.0,1.45,{"s":1.0,"eat":["m0",0,0.2,1],"chew":"m0+0.45"}],
  cam(0.1,-0.1,1.25,5.2,via=[["m0+0.5",{"d":4.6}]])]),
P("gzchaos","the judge bangs his hammer until it breaks in half",judge([{"t":0,"pose":"scream","mood":"angry"}])+[seal(-3.0),["gavel_snap",0.75,-1.5,0,{"y":1.47,"s":1.3,"bang":[0.25,0.6,"m0-0.32"],"snap":"m0"}],
  cam(0.15,-1.75,1.95,4.6,via=[["m0",{"d":4.1}]])]),
P("gzfaint","the other lawyer faints on the floor",TABLE(0.9,1.5,"THE PEOPLE")+[LO(),
  gary(-0.3,0.3,0,[{"t":0,"pose":"cover","mood":"shock"},{"t":0.35,"pose":"fall","mood":"dead"},{"t":1.0,"pose":"lie","mood":"dead"}]),
  cam(-0.1,0.2,1.0,5.6,via=[["0.6",{"y":0.7,"d":5.0}]])]),
P("gzwin","not guilty: he cheers, the goose flaps his wings and confetti falls",judge([{"t":0,"pose":"facepalm","mood":"sad"}],-2.6)+[seal(-3.1),
  A("hero",-0.55,0.3,0,[{"t":0,"pose":"stand","mood":"shock"},{"t":"m0","pose":"cheer","mood":"happy"}]),
  ["court_goose",0.6,0.25,-0.2,{"s":1.0,"flap":[["m0",0],["m0+0.2",1]]}],
  ["confetti_rain",0,0.4,0,{"at":"m1-0.2","w":3.0}],
  cam(0,0.2,1.35,6.2),["cam_word",0,0,0,{"text":"NOT GUILTY","at":"m0","dur":1.2,"up":0.3}]]),
P("gzhug","the goose hugs him with both wings",[LO(),
  A("hero",-0.34,0.2,0.75,[{"t":0,"pose":"hug","mood":"love"}]),
  ["court_goose",0.3,0.2,-0.95,{"s":1.0,"hug":[[0.1,0],[0.5,1]]}],
  cam(0,0.2,1.25,4.8,to={"d":4.3},T=1.2,lin=True)]),
P("gzbag","the goose takes a bag from under his wing and hands it to him: it is full of cash",[LO(),
  A("hero",-0.5,0.2,0.6,[{"t":0,"pose":"stand","mood":"confused"},{"t":0.5,"pose":"grab","mood":"confused"},{"t":"m0","pose":"stand","mood":"money"}]),
  ["court_goose",0.42,0.2,-0.7,{"s":1.0,"bag":[[0.1,0],[0.55,1]]}],
  ["money_bag",4.0,0,0,{"s":1.7}],["heap",4.0,-1.6,0,{"of":"cash","w":2.2,"h":0.9,"decor":True}],
  cam(0,0.2,1.2,4.9,cuts=[{"t":"m0-0.05","x":4.0,"y":0.6,"z":0,"d":3.1,"pitch":0.12}])]),
P("gzlook","he looks at the goose, the goose looks at him",[LO(),
  A("hero",-0.5,0.2,0,[{"t":0,"pose":"stand","mood":"scared","glance":"right"}]),
  ["court_goose",0.5,0.2,0,{"s":1.0,"look":[[0,0],["m0+0.1",-0.75]]}],
  cam(-0.5,0.2,1.5,2.9,cuts=[{"t":"m0-0.05","x":0.5,"y":1.2,"z":0.2,"d":2.7}])]),
P("gzhonk","the goose honks as loud as he can",[LO(),["court_goose",0,0,0,{"s":1.0,"honk":[0.2,0.75]}],
  cam(0.05,0,1.25,3.8,via=[[0.2,{"d":3.2}]])]),
P("gzcops","the hallway: three cops with donuts and coffee turn around at the same time",[
  ["wall_art",0,-3.02,0,{"items":[["poster",0,3.05,1.3,0.6,0,{"t":"COURT SECURITY","head":"#1d3a6a"}]]}],["vending",1.6,-2.6,0,{}],["water_cooler",-1.6,-2.6,0,{}],
  A("cop",-0.85,0.1,3.14,[{"t":0,"pose":"eat","mood":"happy","prop":"donut"},{"t":0.55,"pose":"stand","mood":"angry","ry":0.25}]),
  A("detective",0,-0.6,3.14,[{"t":0,"pose":"drink","mood":"happy","prop":"coffee"},{"t":0.65,"pose":"stand","mood":"angry","ry":0}]),
  A("cop",0.85,0.1,3.14,[{"t":0,"pose":"eat","mood":"happy","prop":"donut"},{"t":0.75,"pose":"point","mood":"angry","ry":-0.25}],s=1.06),
  cam(0,-0.2,1.4,6.4,to={"d":5.9},T=1.4,lin=True)],wall="#d8cdb8",floor="#8a8f9a"),
P("gzrun","he runs down the street with the bag, the goose flaps next to him and a cop runs behind",[
  ["run_world",0,0,0,{"kind":"town","dir":"side","v":6.5}],
  A("cop",-1.25,-0.5,1.0,[{"t":0,"pose":"run","mood":"angry"}],lead=0.2),
  A("hero",-0.1,0.3,-1.0,[{"t":0,"pose":"run","mood":"scared"}],lead=0.4),
  ["court_goose",0.95,0.35,1.1,{"s":0.95,"flap":1,"i":2}],
  cam(-0.1,0.3,1.3,7.6,depth=90,to={"d":7.2},T=1.4,lin=True)],OUT,ground="#7cc95a",floor="#7cc95a"),
P("gzdrive","the getaway: a red convertible seen from the front, the goose drives, he rides next to him, police cars behind",[
  ["run_world",0,0,0,{"kind":"town","dir":"front","v":15,"bare":1}],["goose_car",0,0,0,{"honk":[0.7]}],
  A("hero",-0.45,-0.42,0,[{"t":0,"pose":"sit","mood":"scared"}],y=0.5,legs=False),
  ["police_car",-2.3,-9.0,0,{}],["police_car",2.4,-13.0,0,{}],
  cam(0,0,1.25,6.6,pitch=0.08,depth=90,to={"d":6.1},T=1.4,lin=True)],OUT),
P("gznews","a tv with the news: the car chase is on every channel",[
  ["news_wall",0,-0.4,0,{"text":"GOOSE ON THE RUN"}],
  ["wall_art",0,-3.02,0,{"items":[["frame",-1.2,3.0,0.7,0.6,0,{"of":"duck","c":"#5a3a24"}],["clock",1.2,3.1,0.55,0.55]]}],
  cam(0,-0.4,1.3,6.6,to={"d":5.8},T=1.6,lin=True)],wall="#5a6a8a",floor="#4a3a30"),
P("gzask","close on the two of them in the car: he leans over to the goose and asks where the bathroom is",[
  ["run_world",0,0,0,{"kind":"town","dir":"front","v":15,"bare":1}],["goose_car",0,0,0,{"look":[[0,0],["m0",0.7]]}],
  A("hero",-0.45,-0.42,0,[{"t":0,"pose":"sit","mood":"scared"},{"t":"m0-0.2","pose":"sit","mood":"confused","glance":"left","voice":"main","rz":-0.18}],y=0.5,legs=False),
  ["police_car",-2.3,-9.0,0,{}],["police_car",2.4,-13.0,0,{}],
  cam(0,-0.3,1.5,4.5,pitch=0.05,depth=90,via=[["m0",{"d":3.9}]])],OUT),
]
places(pl)
E_,G_,J_=M(),M("secondary",0.8,pose="talk"),M("boss",0.8,pose="talk")
sc=[
S(1,"You're so cooked on zaza you can't find the bathroom. You pick a door. It's a courtroom. Everybody stands up.",seen={"bathroom":"door","door":"door"},beats=[
  B("You're so","gzhall",head="SO COOKED ON ZAZA",hi="CAN'T FIND THE BATHROOM",marks=["pick"],graphic=[M(pose="walk",mood="confused")]),
  B("It's a","gzenter",marks=["Everybody"],shows="trial")]),
S(2,"So you sit in the lawyer's chair. The judge says, is the defense ready? You say, I was built for this. You have no idea what a ^damn defense is.",[
  B("So you","gzsit",marks=["lawyer's"]),
  B("The judge","gzjudge",[E_,J_],shows="trial"),
  B("You say","gzready"),
  B("You have","gzidea",hit=True)],says=[{"who":"boss","text":"is the defense ready?"}]),
S(3,"Your client is a goose. In a tie. They say he robbed a bank. There's a video. Of a goose. Robbing a bank. Staring into the camera.",[
  B("Your client","gzclient",marks=["goose","tie"]),
  B("They say","gzvideo",[E_,G_],marks=["bank","video","goose","Robbing"]),
  B("Staring","gzstare",hit=True)]),
S(4,"The other lawyer yells, he did it! You jump up. Objection! The judge says, on what grounds? You say... bad energy. The jury gasps. The judge says, I'll allow it.",[
  B("The other","gzpros",[E_,M("secondary",0.8,pose="scream",mood="angry")]),
  B("You jump","gzobj",marks=["Objection"]),
  B("The judge says, on","gzgrounds",[E_,J_],shows="trial"),
  B("You say","gzvibe",marks=["bad"]),
  B("The jury","gzgasp",shows="trial",snd=[["gasp",0.25,0.7]]),
  B("The judge says, I'll","gzallow",[E_,J_],hit=True)],says=[{"who":"secondary","text":"he did it!"},{"who":"boss","text":"on what grounds?"},{"who":"boss","text":"I'll allow it."}]),
S(5,"Now you're pacing like you know what the ^hell you're doing. You lean on a table. There is no table.",[
  B("Now you're","gzpace"),
  B("You lean","gzlean",marks=["no"])]),
S(55,"So you give the speech from the floor. Look how low justice has fallen. The jury is crying. A grandma throws her shoe.",[
  B("So you","gzfloor"),B("Look","gzlow",[M(pose="lie",mood="love")],hit=True),
  B("The jury","gzcry",shows="trial",snd=[["sobs",0.1,0.6]]),
  B("A grandma","gzshoe",[E_,M("grandma",0.2,pose="throw",mood="angry")],marks=["shoe"])]),
S(6,"Your first witness is a loaf of bread. You say, tell them what you saw. Nothing. Then your client eats the witness.",[
  B("Your first","gzbread",marks=["tell"]),
  B("Nothing","gzquiet",snd=[["crickets",0.05,0.6]]),
  B("Then your","gzeat",marks=["eats"],hit=True)],figurative=["eats"]),
S(7,"Total chaos. The judge breaks his hammer. The other lawyer faints. Not guilty! Confetti.",[
  B("Total","gzchaos",[E_,J_],marks=["breaks"],shows="trial",snd=[["gavel",0.25,0.7],["gavel",0.6,0.7],["crash",1.5,0.5]]),
  B("The other","gzfaint",[E_,G_],snd=[["thud",0.9,0.7]]),
  B("Not","gzwin",marks=["guilty","Confetti"],snd=[["cheer",0.5,0.5]])]),
S(8,"The goose hugs you. He hands you a bag. Full of cash. You look at him. He looks at you. He honks. Every cop turns around.",[
  B("The goose","gzhug"),
  B("He hands","gzbag",marks=["cash"]),
  B("You look","gzlook",marks=["He"]),
  B("He honks","gzhonk",hit=True,snd=[["horn",0.2,0.7],["horn",0.75,0.7]]),
  B("Every cop","gzcops",[E_,M("cop",0.8)])],figurative=["hands you"]),
S(9,"Now you're running. The goose is driving. You're on every channel. And you lean over. Hey. I still need that bathroom.",[
  B("Now you're","gzrun"),
  B("The goose","gzdrive",snd=[["siren",0.1,0.4],["horn",0.7,0.6]]),
  B("You're on","gznews"),
  B("And you","gzask",marks=["Hey"],head="",hi="")],pause_before=0.0,figurative=["driving"]),
]
for s in sc:
    for b in s["visual"]["beats"]: b.pop("crowd",None)
sc[-1].pop("pause_before")
for i,x in enumerate(sc): x["id"]="s%d"%(i+1)
EP("2027-01-01-goose-lawyer-01-en","What If You Got So Cooked You Became A Goose's Lawyer?",sc,
   exp={"cast":"secondary"},experiment="réplica del vídeo del juicio de la oca (Luis, 29-12): fumado, acaba de abogado de una oca",
   comment_hook="«Bad energy» como objeción; el testigo es una barra de pan y el cliente se lo come; ¿encontró el baño?")
