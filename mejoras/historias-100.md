# 100 historias y sus escenarios (19-12-2026)

Luis: «piensa en 100 historias y en los 100 escenarios que necesitarían, y añádelos al motor para que GitHub los use en sus historias».
Cada escenario está en `cutaway/render/src/kit_places.json` (nombre `toon_<name>`), en `spec.json → info_backgrounds` y pasa `check_sets.mjs`.
Las pruebas automáticas (`testlane`) los ven por su descripción. El relleno automático (`Dressing.ts`) y la luz (`lightDarkRoom`) se aplican también.

| # | Escenario | Historia (idea de partida) | Qué hay |
|---|---|---|---|
| 1 | `toon_dmvline` | What if the DMV line took so long you aged into a senior discount? | DMV waiting room: rows of plastic chairs, number screen, service counter |
| 2 | `toon_hoahall` | What if the HOA fined you for having fun? | community center room for the HOA meeting: podium, folding chairs, flag, rules board |
| 3 | `toon_juryroom` | What if you were the only juror who stayed awake? | jury deliberation room: long table, whiteboard, water cooler, bookshelf |
| 4 | `toon_taxoffice` | What if your taxes filed you instead? | tax preparer office: desks with computers, filing shelves, sad plant |
| 5 | `toon_waterpark` | What if the lazy river had a speed limit? | indoor water park hall: pool, lounge chairs, lifeguard chair, palms |
| 6 | `toon_bowlalley` | What if the bowling pins unionized? | bowling alley: lanes area, ball returns, shoe counter, neon |
| 7 | `toon_escaperoom` | What if the escape room didn't want you to leave? | escape room: bookshelves, locked door, clue board, old desk |
| 8 | `toon_yogastudio` | What if your yoga instructor was way too intense? | yoga studio: mats, plants, mirror wall, speakers |
| 9 | `toon_nailsalon` | What if your nail tech knew all your secrets? | nail salon: manicure stations, mirrors, polish shelves, waiting chairs |
| 10 | `toon_tattooshop` | What if your tattoo artist misspelled your whole life? | tattoo parlor: artist chair, flash art wall, display case, neon |
| 11 | `toon_pawnshop` | What if the pawn shop guy lowballed your soul? | pawn shop: glass display cases, guitars, TVs, counter |
| 12 | `toon_thrifted` | What if your thrift store jacket came with a previous life? | thrift store: clothing racks, shelves, mirror, counter |
| 13 | `toon_voteplace` | What if the voting booth asked you a follow-up question? | polling place in a school gym: booths, flags, sign-in table |
| 14 | `toon_blooddrive` | What if the blood drive cookies were the real reason? | blood donation center: medical recliners, cookie table, posters |
| 15 | `toon_daycare` | What if the daycare kids ran a corporation? | daycare playroom: small desks, toy shelves, colorful rug, board |
| 16 | `toon_vetwait` | What if your dog's vet bill was higher than your rent? | vet waiting room: benches, pet food shelf, front desk, fish tank |
| 17 | `toon_orthodontist` | What if your braces picked up radio stations? | orthodontist office: dental chair, x-ray board, cabinets |
| 18 | `toon_courtclerk` | What if small claims court got very big? | small claims courtroom: judge bench, flags, rows, wood panels |
| 19 | `toon_bingonight` | What if grandma was a bingo legend? | church basement bingo night: long tables, number board, coffee urn |
| 20 | `toon_talentshow` | What if the school talent show went national? | school auditorium stage with curtain, mic and rows |
| 21 | `toon_spellbee` | What if the spelling bee word was your ex's name? | spelling bee stage: podium, judges table, banner |
| 22 | `toon_mealprep` | What if your meal prep containers judged you? | home kitchen with meal prep: counters, fridge, stove, shelves |
| 23 | `toon_airbnb` | What if your Airbnb had 47 house rules? | Airbnb living room: sofa, TV, house rules board, plant |
| 24 | `toon_startuphq` | What if the startup had a ping pong table but no product? | tech startup office: beanbags, ping pong table, screens, neon |
| 25 | `toon_callcenter` | What if customer service put YOU on hold? | call center: rows of desks with headsets, big screen of hold times |
| 26 | `toon_realtyopen` | What if the open house was a little too open? | open house living room: staged sofa, fruit bowl, realtor sign, flowers |
| 27 | `toon_crossfitbox` | What if CrossFit guys had to stop talking about CrossFit? | CrossFit gym: squat racks, tire, rope, whiteboard WOD |
| 28 | `toon_dentalbill` | What if your dentist charged by the scream? | dental billing front desk: counter, card reader, waiting chairs, fish tank |
| 29 | `toon_pharmacyline` | What if the pharmacy line had a waitlist? | pharmacy pickup counter with queue rails and shelves |
| 30 | `toon_gamestop` | What if the game store guy was a final boss? | video game store: shelves of games, demo TV, counter, posters |
| 31 | `toon_fancyrest` | What if the fancy restaurant portion was invisible? | fine dining restaurant: white tables, chandelier, piano, wine shelf |
| 32 | `toon_hibachi` | What if the hibachi chef aimed for your mouth every time? | hibachi restaurant: grill tables, lanterns, chef counter |
| 33 | `toon_sportsbar` | What if your fantasy football team became real? | sports bar: big screens, bar counter, stools, jerseys |
| 34 | `toon_winecellar` | What if a wine tasting got way too honest? | wine tasting room: barrels, shelves of bottles, tasting counter |
| 35 | `toon_comicshop` | What if the comic shop owner tested you before selling? | comic book store: long boxes, shelves, poster wall, counter |
| 36 | `toon_goodwillbin` | What if the outlet bins had a boss fight? | outlet thrift bins warehouse: big bins, shopping carts, signs |
| 37 | `toon_bankvault` | What if the bank vault was just a guy named Steve? | bank vault room: safe deposit boxes, teller counter, velvet rope |
| 38 | `toon_standupclub` | What if the comedy club heckler was your mom? | comedy club: small stage with brick wall, mic, tables, neon |
| 39 | `toon_arcadebar` | What if the arcade claw machine was rigged by the government? | barcade: arcade cabinets, bar counter, neon, stools |
| 40 | `toon_spaday` | What if the spa was so relaxing you forgot your name? | day spa: massage beds, plants, candles, robe rack |
| 41 | `toon_carwashlot` | What if the car wash took it personally? | drive-through car wash lot with brushes building, cones and vacuum stations |
| 42 | `toon_costcolot` | What if Costco samples ran out forever? | warehouse club parking lot: giant store, cart corral, cars |
| 43 | `toon_pumpkinpatch` | What if the pumpkin patch had a pumpkin mafia? | fall pumpkin patch: hay bales, pumpkins, barn, corn |
| 44 | `toon_xmaslot` | What if the Christmas tree lot guy was Santa's rival? | Christmas tree lot: rows of pine trees, string lights, small hut |
| 45 | `toon_mallparking` | What if Black Friday parking became a war zone? | huge mall parking lot full of cars and light poles |
| 46 | `toon_gasstation` | What if the gas station sushi was actually good? | roadside gas station with pumps, convenience store and ice box |
| 47 | `toon_rvpark` | What if your RV neighbors had a feud with yours? | RV park: tents, picnic tables, campfire, trees |
| 48 | `toon_dogpark` | What if dogs ran the dog park HOA? | fenced dog park: benches, trees, fire hydrant, trash can |
| 49 | `toon_cornmaze` | What if you got lost in a corn maze for a decade? | corn maze entrance: tall corn walls, hay, scarecrow-ish sign |
| 50 | `toon_lemonstand` | What if a kid's lemonade stand went public? | suburban sidewalk with kid lemonade stand and houses |
| 51 | `toon_garagesale` | What if your neighbor's garage sale was selling your stuff? | driveway garage sale: tables of junk, house, signs |
| 52 | `toon_frontyard` | What if your Christmas lights were visible from space? | suburban front yard with inflatables vibe: house, snowman, trees |
| 53 | `toon_fishingdock` | What if the fish caught you? | lake fishing dock: boats, water, cooler, trees |
| 54 | `toon_hikingtrail` | What if a hiking trail had customer reviews? | mountain hiking trailhead: pines, rocks, sign post, bench |
| 55 | `toon_skilodge` | What if you skied without ever learning how? | ski resort base: snow, pines, lodge, ski lift poles |
| 56 | `toon_minigolf` | What if mini golf turned into a blood sport? | mini golf course: windmill-ish castle, flags, fake grass, palms |
| 57 | `toon_drivein` | What if the drive-in movie watched you back? | drive-in theater at night: big screen, parked cars, snack stand |
| 58 | `toon_rodeoarena` | What if the rodeo bull wanted a raise? | rodeo arena: fences, bleachers, hay bales, flags |
| 59 | `toon_countyfair` | What if the county fair pie contest got rigged? | county fair: ferris wheel, carnival tent, food stalls |
| 60 | `toon_stadiumlot` | What if a tailgate lasted longer than the season? | stadium parking lot tailgate: grills, canopies, coolers, cars |
| 61 | `toon_protest` | What if two neighbors protested each other's lawns? | town hall steps with protest signs, flags and fountain |
| 62 | `toon_parade` | What if a parade float went rogue? | main street parade: storefronts, barriers, balloons, crowd |
| 63 | `toon_busterm` | What if the Greyhound bus had a plot twist? | bus terminal exterior: bus shelter, buses, benches |
| 64 | `toon_roadtrip` | What if your road trip GPS had trust issues? | desert highway rest stop: sign post, cactus, diner, car |
| 65 | `toon_cruiseship` | What if the cruise buffet was a battlefield? | cruise ship pool deck: pool, loungers, umbrellas, water slide |
| 66 | `toon_beachvolley` | What if beach volleyball got way too serious? | beach volleyball court: net, umbrellas, cooler, lifeguard tower |
| 67 | `toon_highschoolfb` | What if the homecoming game had a halftime coup? | high school football field: goalposts, bleachers, scoreboard |
| 68 | `toon_suburbstreet` | What if every house on your street was the same guy? | identical suburban houses in a row, mailboxes, lamps |
| 69 | `toon_farmersmkt` | What if the farmers market kale fought back? | farmers market: stalls with canopies, crates, food truck |
| 70 | `toon_skatepark2` | What if a dad tried to impress the skate kids? | concrete skate park: ramps (slides), rails, graffiti wall |
| 71 | `toon_weddingdj` | What if the wedding DJ only played one song? | wedding reception DJ corner: DJ booth, speakers, dance floor, flowers |
| 72 | `toon_babyshower` | What if the gender reveal revealed something else? | baby shower living room: gift table, balloons, sofa, cake |
| 73 | `toon_officeparty` | What if the office holiday party had a hostage negotiator? | office holiday party: decorated desks, tree, punch bowl table |
| 74 | `toon_thanksgiving` | What if Thanksgiving dinner was a debate tournament? | family dining room on Thanksgiving: long table, cabinet, fall decor |
| 75 | `toon_superbowlden` | What if you watched the Super Bowl with the referees? | living room Super Bowl party: big TV, couch, snacks table, jerseys |
| 76 | `toon_dormroom` | What if your college roommate was a raccoon in a hoodie? | college dorm room: two beds, desks, posters, mini fridge |
| 77 | `toon_frathouse` | What if the frat house had a strict bedtime? | frat house basement: pool table, couches, flags, kegs vibe |
| 78 | `toon_lecturehall` | What if the professor graded on vibes? | college lecture hall: tiered rows, podium, big screen |
| 79 | `toon_financelab` | What if the stock market was run by toddlers? | Wall Street trading floor: desks with screens, ticker board, flags |
| 80 | `toon_ceooffice` | What if you accidentally became CEO for a day? | corner CEO office: big desk, leather chair, trophy case, skyline windows |
| 81 | `toon_newsroom` | What if the weatherman predicted your love life? | local TV newsroom: news desk, cameras, studio lights, green screen |
| 82 | `toon_podcastbro` | What if a podcast bro interviewed a toaster? | podcast studio: mics, foam wall, neon, ring light |
| 83 | `toon_influencerloft` | What if your influencer roommate filmed everything? | influencer loft: ring lights, pink sofa, neon, plants |
| 84 | `toon_crypto` | What if your crypto wallet started talking? | crypto bro apartment: multiple monitors, server racks, gaming chair, neon |
| 85 | `toon_haunted` | What if the haunted house was scared of you? | haunted house foyer: dusty stairs, portraits, candles, cobwebs |
| 86 | `toon_bunker` | What if a doomsday prepper had too much stuff? | doomsday bunker: shelves of cans, cots, radio desk, lockers |
| 87 | `toon_spacecenter` | What if NASA hired you by accident? | mission control: rows of desks with screens, giant screen of rocket |
| 88 | `toon_museumgala` | What if the museum statue was your ancestor? | museum gala hall: statues on pedestals, velvet ropes, chandelier |
| 89 | `toon_spellingbooth` | What if the photo booth showed your future? | mall photo booth corner: photo booth, kiosk, plants, bench |
| 90 | `toon_waitingroom` | What if the doctor's waiting room had its own time zone? | doctor waiting room: chairs, magazines table, fish tank, TV |
| 91 | `toon_mattress` | What if the mattress store had no beds left? | mattress store showroom: many beds, sale signs, plants |
| 92 | `toon_ikeamaze` | What if you got lost in the flat-pack furniture store? | flat-pack furniture showroom: sofas, shelves, arrows on floor |
| 93 | `toon_applestore` | What if the phone store genius was a real genius? | minimalist phone store: long wooden tables with devices, white walls |
| 94 | `toon_bodega` | What if the bodega cat was the owner? | New York bodega: snack shelves, fridge doors, counter, lotto sign |
| 95 | `toon_pizzaparlor` | What if a pizza delivery took 400 years? | retro pizza parlor: booths, pizza oven, arcade, menu board |
| 96 | `toon_donutshop` | What if a cop and a donut swapped lives? | donut shop: display case of donuts, counter, stools, neon |
| 97 | `toon_buffetline` | What if the all-you-can-eat buffet fought back? | Chinese buffet: long steam table counters, plates, booths |
| 98 | `toon_dmvtest` | What if your driving test instructor was a toddler? | DMV testing room: computers, eye chart, camera, counter |
| 99 | `toon_courtroomtv` | What if a TV judge ruled on your group chat? | TV courtroom set: judge bench, stage lights, audience rows, cameras |
| 100 | `toon_gameshow` | What if a game show prize was your own house? | TV game show stage: podiums, big screen, lights, audience |
