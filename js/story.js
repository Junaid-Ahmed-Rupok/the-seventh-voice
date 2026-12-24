/* The Seventh Voice: Stalingrad. Story script.
   Commands: intro ch card bg cine n(arration) s(peech) c(hoice) look game battle watch if go set mus sfx fx rec end */
(function(){
const n=(...t)=>t.map(x=>({n:x})), s=(w,...t)=>t.map(x=>({s:w,t:x})), F=a=>a.flat(Infinity);
const S={};
S.prologue=F([
{bg:'dhaka',mus:'rain',cam:'in',d:.1},
{intro:'junaid',role:'Mathematician. Dhaka, 2047.',n:"My name is Adolf Junaid. Yes, Adolf, like Hitler. I've had to explain it all my life."},
{bg:'barisal',mus:'radio',cam:'drift'},
n("In January 1943 my grandfather was seven, and starving, in Bengal. One night a voice came out of a radio, speaking his language. It was coming from Stalingrad. From inside Hitler's army.",
"It told him how to stay alive. Then it said its name, once. Adolf Junaid. So when I was born, that is what he called me. Nobody ever found out who the man was."),
{bg:'dhaka',mus:'rain',cam:'in'},
{intro:'shama',role:'Physicist and pilot. His oldest friend.',n:"This is Shama Braun. Her mother is from Dhaka, her father from Munich. Her great-grandfather flew for Hitler's air force, and never came back from Stalingrad. She learned to fly to find out what he saw."},
n("One war, one city, and both our families have a question in it. So we built CHRONOS, a machine that looks into the past."),
s('sys',"> STALINGRAD, 1942. WHAT IF HITLER HAD WON?"),
s('shama',"Junaid, I didn't type that."),
s('junaid',"Neither did I."),
{fx:'heart'},
s('shama',"It isn't looking any more. It's opening. Take my hand. Junaid!"),
{fx:'whiteout'},
n("It took us both. A hundred and five years, in the time it takes to blink. When I could see again, her hand was gone."),
{ch:0,title:'The Ridge',sub:'The Don, August 1942'},
{cine:1},{bg:'title',mus:'war',cam:'in',d:.1},
n("Stalingrad. Nearly two million people were killed, wounded or captured for this city.","I was born fifty-six years after it. I know how it ends."),
s('emil',"You! No papers, no unit? Then you're ours. Take the rifle, Professor!"),
{cine:0},
{battle:'ridge'},
{bg:'ridge',mus:'winter',cam:'drift'},
{if:'kills',then:n("I counted. I can't not. {kills} of them, by me.")},
s('emil',"First one's the worst. That's what they told me. It isn't true."),
n("The wounded go on calling until about three. German first, then Russian, then only one word, and it's the same word in both."),
n("It's only then, in the quiet, that I notice. He called me Professor. I never told him what I was."),
{fx:'heart'}
]);

S.ch1=F([
{ch:1,title:'The Question',sub:'Dhaka, 2047. One hour before the light.'},
{bg:'dhaka',mus:'rain',cam:'in'},
n("I had one more reason to build CHRONOS, and only Shama knew it. My last model chose where the rescue boats would go. It left out one island, Char Alo. 312 people."),
s('shama',"You're still working? You hum when you work, Junaid. You stop when you lie."),
s('shama',"Our sponsor called again. He asked me about the humming. Isn't that a strange thing for him to know?"),
n("One recording of my grandfather survives. Somebody is asking him about my name."),
{rec:'karim'},
s('karim',"ওই আদল্ফ না রে। আরেকজন ছিল।\n(Not that Adolf. There was another one.)"),
n("That night I typed in my own question, about the island. The machine answered with a question I had never asked."),
{fx:'power'},
s('sys',"> STALINGRAD, 1942. WHAT IF HITLER HAD WON?"),
{fx:'whiteout'},
{bg:'office',mus:'dread',cam:'in'},
{card:'Army headquarters, late August 1942'},
s('veith',"Dr Konrad Veith. In that trench you told people what would happen at Dieppe. Then it happened. How?"),
{c:[
 {t:'"I\'m a mathematician. I see patterns."',set:{veith:1},r:F([s('veith',"Patterns have error bars, Herr Junaid. You had none. That is memory.")])},
 {t:'"I read it in a history book."',set:{veith:2},r:F([s('veith',"Do you know, I almost believe you. You look at us the way one looks at a photograph.")])},
 {t:'Say nothing.',r:F([s('veith',"Good. The first honest answer I have had this week.")])}]},
s('veith',"And that first name. Somebody has heard about it. He would like to see the man it belongs to. Tonight.")
]);

S.wolf=F([
{ch:2,title:'The Forest',sub:'Near Vinnytsia, Ukraine, 02:00'},
{cine:1},
{bg:'wolf_yard',mus:'dread',cam:'push',d:.1},
n("Six hundred kilometres by air. A forest with no birds in it."),
s('veith',"Don't offer your hand. Don't correct him. Don't look at the left arm."),
{bg:'wolf_hall',mus:'dread',cam:'push',d:.1},
n("Forty-one steps. I count them, because it's the only thing in here that belongs to me."),
{fx:'heart'},
{bg:'wolf_room',mus:'heart',cam:'push',d:.1},
{intro:'hitler',role:'Dictator of Nazi Germany. He started this war.',n:"He doesn't turn around. Nobody at the table is breathing properly."},
s('hitler',"They tell me you know what will happen."),
s('junaid',"I know what did."),
s('hitler',"And that you carry my name."),
{cine:0},
{c:[
 {t:'"It isn\'t yours."',set:{defied:1},r:F([{cine:1},s('junaid',"It was given to me by a man who had been hungry. It isn't yours."),n("Somewhere to my right a pencil stops moving.")])},
 {t:'"It\'s only a name."',r:F([{cine:1},s('junaid',"It's only a name."),s('hitler',"There is no such thing.")])},
 {t:'Look at the left hand.',set:{hand:1},r:F([{cine:1},n("It's behind his back, holding the other one still. It doesn't want to be held."),n("Every photograph in my grandfather's schoolbook had been cropped at the elbow.")])}]},
{bg:'wolf_shadow',mus:'heart',cam:'drift',d:.1},
s('hitler',"This city. How long?"),
n("I look at the map. A million people are standing on it, in pins."),
s('junaid',"You don't take it."),
{fx:'boom'},
s('hitler',"Veith said you would say that. The same words. He wrote them down for me on Sunday."),
n("The shadow on the wall doesn't move. The man in front of it does, a little, like something under a cloth."),
s('hitler',"He has seen the war in a book, and one hill. Send him to the city. Let him see that."),
s('hitler',"If he is a prophet, he will live."),
n("I expected a monster. It was a tired man who wouldn't turn round, and everyone in the room was helping him."),
{fx:'dim'},
{cine:0}
]);

S.ch2=F([
{ch:3,title:'The Train',sub:'East of the Don, September 1942'},
{bg:'train',mus:'train',cam:'drift'},
s('emil',"They say you met him. What's he like?"),
s('junaid',"Smaller than the fear of him."),
n("Something orange is moving along the horizon. Emil turns his face to the wall. He has done this before."),
{look:[
 {x:.46,y:.44,l:'Look out of the window',set:{looked:1},d:["A village. Sixteen chimneys, still standing. Nothing else is.","There's no fighting here. This was done afterwards, by people with time."]},
 {x:.48,y:.77,l:'Emil\'s letter',set:{emil:1},d:["\u201cDear Mama, the land is very flat and the sunsets are red.\u201d The sunset was two hours ago."]}
],need:1,prompt:'The train slows down'},
{c:[
 {t:'"Emil. Look at it."',if:'looked',set:{emil:1,emilsaw:1},r:F([s('emil',"They told us partisans."),s('junaid',"Do partisans live in all sixteen?")])},
 {t:'Draw the chimneys.',set:{drew:1},r:F([n("Sixteen lines and the date. Somebody should have the date.")])},
 {t:'Say nothing.',r:F([n("It feels like kindness. It is the same kind I showed at Char Alo.")])}]},
{watch:'emil',intro:"The watch came through with me. It holds seven questions. One question about Emil Brandt. The answer is always true, and once I've read it, nothing I do can change it.",
 a:"BRANDT, EMIL. Signals. Missing, Stalingrad pocket, January 1943. No further record."}
]);

S.sky=F([
{ch:4,title:'The Eagles',sub:'An airfield west of Stalingrad, September 1942'},
{bg:'airfield',mus:'war',cam:'in'},
n("The train stops at an airfield, because the railway after it no longer exists."),
s('shama',"You're late, Junaid."),
n("I know that voice. It is a hundred and five years too early."),
s('junaid',"Shama?"),
s('shama',"The light took me a second after it took you. I came down in a field, beside a fighter without a scratch on it, and a pilot who had just died."),
n("She holds out his papers. Braun. In the photograph he has her eyes."),
s('shama',"My great-grandfather. I've wanted to meet him all my life, and I was ten minutes late."),
n("So she put on his jacket. She has his name, his aeroplane and his accent, and they have run out of pilots."),
s('shama',"Dr Veith signed my papers. He didn't ask me a single question. Doesn't that frighten you?"),
s('emil',"Is she your wife, Professor?"),
s('shama',"I'm his error bar."),
{c:[
 {t:'"You should have stayed in Dhaka."',r:F([s('shama',"And let you do the arithmetic alone? The last time you did that, it cost an island.")])},
 {t:'"Can you teach me to fly?"',set:{fly:1},r:F([s('shama',"You built a machine that bends time. This one only bends air. Sit down and don't touch the red one.")])}]},
s('shama',"I didn't come to win their war. I came to take you home. Until I find out how, we stay useful. Useful people get fed."),
s('shama',"Bombers for the city in one hour. We keep the fighters off them. Get in."),
{battle:'eagles'},
{bg:'airfield',mus:'winter',cam:'drift'},
n("From up there it has no smell. That is how it's done, I think. You take away the smell."),
s('shama',"Six hundred of these, on one Sunday in August. They aimed at the houses. It's in the book, Junaid. I used to skip that page."),
n("She writes a number on the back of her glove, so that she won't be able to wash it off."),
s('shama',"Go with Emil. I'll be above you. If you ever hear an engine and it's humming, that's me.")
]);

S.ch3=F([
{ch:5,title:'The City',sub:'Stalingrad, October 1942'},
{bg:'ruins_day',mus:'war',cam:'in'},
n("You smell it an hour before you see it."),
s('emil',"There's a school at the end of this street. We've taken it four times. Bring grenades."),
{battle:'street'},
{bg:'cellar',mus:'cellar',cam:'in'},
n("Under the school: a stove, a piano, and a woman holding a kitchen knife as if she's tired of it."),
s('vera',"Немцы?\n(Germans?)"),
{c:[
 {t:'Put the gun down.',set:{vera:1},r:F([s('junaid',"Not me. I'm from\u2026 further away."),s('vera',"You came in with them. You shot with them. How far away can it be?")])},
 {t:'Step between Emil and the child.',set:{vera:2},r:F([n("There's a boy behind the piano. I move before I've thought, which almost never happens."),s('vera',"Hm."),n("She puts the knife down. Not far.")])},
 {t:'"We\'ll leave when it\'s quiet."',r:F([s('vera',"It's been quiet twice since August.")])}]},
n("Vera Orlova. She taught music upstairs. The boy is Misha. He isn't hers. She found him under a staircase."),
{look:[
 {x:.45,y:.47,l:'Piano',set:{piano:1,vera:1},d:["Eleven keys still work. Misha plays them in order whenever the shelling starts. \u201cSo that something down here is on purpose,\u201d Vera says."]},
 {x:.42,y:.6,l:'Misha',set:{misha:1},d:["He puts my watch to his ear. \u201cIt doesn't tick. Is it dead?\u201d","\u201cIt's waiting,\u201d I tell him."]},
 {x:.73,y:.68,l:'Stove',d:["Burning the legs of school desks. There are names carved in them."]}
],need:1,prompt:'Wait for the shelling to stop'},
s('vera',"They took my father in thirty-seven, for a joke. I'm not here for Stalin. I'm here because this is my street."),
s('misha',"You're late. Last time you came in the morning."),
s('junaid',"I've never been here before."),
s('misha',"You say that every time. You let me hold the watch, and then everything goes white, and you forget. I don't forget. I was holding it."),
s('vera',"He has a fever. He says things."),
s('misha',"Six times. You asked me to keep this."),
n("He takes a folded page out of the piano. It's my paper. It's my handwriting. I have never seen it before in my life."),
{fx:'heart'},
n("\u201cDo not tell Veith about the bridge. I told him.\u201d Then my own initial, pressed so hard that it tore the page."),
{watch:'vera',intro:"One question about Vera Orlova. True, and final.",
 a:"ORLOVA, VERA. Teacher of music. Listed among the living, Stalingrad district, March 1943."},
{c:[
 {t:'Leave them the bread and your gloves.',set:{vera:1,bread:1,misha:1},r:F([n("Emil puts his chocolate on the piano, squarely in the middle, like a man paying a bill.")])},
 {t:'Leave nothing, and forget the door.',r:F([n("It's the safest thing. I tell myself that all the way to the bunker.")])}]}
]);

S.ch4=F([
{ch:6,title:'The Map',sub:'Sixth Army sector, 18 November 1942'},
{bg:'bunker',mus:'dread',cam:'in'},
s('veith',"You lived. I was sure you would. Now earn it. The army has said three more days for sixty days. How does it end?"),
n("The page is folded inside my glove. They're all looking at the middle of the map. I pick up the chalk."),
{game:'map'},
n("Two thin lines of frozen men, with nothing behind them. One bridge. At dawn a million soldiers will come out of the fog and close on it like a pair of hands."),
n("And I can see the answer. Move the armour tonight. Let them come, and shut the door behind them. The Soviet Union would not lose a battle. It would lose the war."),
s('veith',"You've stopped humming."),
{fx:'heart'},
n("The page says don't tell him. It doesn't say why. I am a mathematician. I have never in my life been able to leave a why alone."),
s('sys',"> WHAT IF"),
n("CHRONOS doesn't show you a picture. It makes you live there."),
{c:[{t:'Ask the watch. "What if I tell him?"',set:{whatif:1},r:[]}]},{spend:1},
{fx:'whiteout'}
]);

S.ch5=F([
{ch:7,title:'The Winter We Won',sub:'What if'},
{bg:'bunker',mus:'dread',cam:'in'},
s('junaid',"From the north, here, and the south, here. The nineteenth, at dawn. Move everything you have."),
s('veith',"Then you'll want to be there. First from above. After that, I've found you a tank."),
s('shama',"I'll fly cover. Not for them. Somebody has to write down what this does."),
{battle:'stuka'},
{battle:'armour'},
{bg:'after',mus:'victory',cam:'in'},
n("By December there is no Don Front. The city falls on a Sunday. It burns for three days."),
s('emil',"They say you did this. The whole army's talking about it."),
{c:[
 {t:'"I moved some arrows."',r:F([s('emil',"That's what Dr Veith said you'd say. He was so proud.")])},
 {t:'"How many, Emil?"',set:{asked:1},r:F([s('emil',"How many what?"),n("Then he understands. He looks at the fire.")])}]},
n("Moscow in May. Everyone uses my first name now. They say it warmly.")
]);

S.world=F([
{ch:8,title:'Where It Stops',sub:'What if. June 1943'},
{bg:'airfield',mus:'dread',cam:'in'},
s('veith',"They have one thing left, and it burns. The oil at Baku. Put it out, Herr Junaid. Or rather, don't."),
s('shama',"I'll fly beside you. I want to see where it stops."),
{battle:'heinkel'},
{bg:'airfield',mus:'void',cam:'drift'},
n("The Soviet Union ends on a Tuesday, in a railway car, with a borrowed pen."),
s('shama',"They've printed new maps. Look at the next arrow."),
n("It goes through Persia. It goes through Karachi. It stops, for now, at a river I learned to swim in."),
s('veith',"India is hungry, and the British are tired. We'll be welcomed. And you two even speak the language."),
s('shama',"Dhaka. You want us to bomb Dhaka."),
s('veith',"Only the railway."),
s('shama',"Of course. We'll go in the morning."),
n("She isn't humming when she says it."),
{fx:'dim'},
{card:'The next morning, over the delta'},
n("She waits until she can see the river. Then she turns round and flies straight at the bombers."),
n("She gets four of them before our own fighters find her. I watch her go down into the green, east of Barisal, with the smoke drawn out behind her like a line under a sum."),
s('emil',"The captain says leave her. I say there are five of us, and a path."),
{battle:'jungle'},
{bg:'greenhell',mus:'winter',cam:'in'},
s('shama',"They were shouting in Bangla. Did you hear? \u201cMa.\u201d All of them. \u201cMa.\u201d"),
n("I heard. I understood every word. That was the only thing that was different about this battle."),
{if:'kills',then:n("{kills}. Some of them had my grandmother's accent.")},
s('shama',"So this is where it stops. It doesn't. It goes all the way round until it gets to you."),
{c:[
 {t:'"I\'ll carry you out."',r:F([s('shama',"You'll carry me to them. No. Put me by the wing. It's the only thing here with a flower on it.")])},
 {t:'"Tell me what to do."',r:F([s('shama',"You have never in your life asked me that. Go and look at what you won, Junaid. All of it. Somebody should.")])}]},
n("She hums, so that I won't hear how bad it is. It's my tune. She stops a little before it gets light."),
{fx:'heart'},
{bg:'archive',mus:'archive',cam:'in'},
{card:'That autumn'},
s('veith',"You asked what happens next. Nobody asks that. Come, it's your work as much as anyone's."),
{look:[
 {x:.75,y:.86,l:'The card box',d:["A punched card for each household. Column nine is a single hole: FEED, or DO NOT FEED."]},
 {x:.53,y:.9,l:'The plan',d:["Typed in 1941, before the first shot. It needed only one thing: that we should win. It has a number in it. Thirty million."]},
 {x:.62,y:.62,l:'An open drawer',set:{drawer:1},d:["Six notebooks, side by side. The same make as mine. The same coffee ring on the third one.","I open them all at the last page. Six times, in my own handwriting, the same word. Return."]},
 {x:.4,y:.95,l:'A list on top',set:{list:1},d:["ORLOVA, VERA. Music teacher. Column nine.","Under her name, in another hand: one child, not hers."]}
],need:3,prompt:'Look at what you won'},
{c:[
 {t:'"I didn\'t know."',r:F([s('veith',"Of course you did. You always say that here. You are usually standing a little to the left.")])},
 {t:'"Take her name off."',set:{vera:1},r:F([s('veith',"My dear Adolf. It isn't a list of names. It's a list of everyone.")])},
 {t:'Tear up the card.',set:{tore:1},r:F([n("It makes a very small sound. Veith opens a drawer and shows me the duplicate.")])}]},
{fx:'heart'},
n("He turns back his cuff. On his wrist is my watch. The same seven marks. All seven are dark."),
s('veith',"You built CHRONOS. I paid for it. I was your sponsor, Junaid. I used to ring your office and ask your friend whether you still hummed."),
s('junaid',"You're from Dhaka?"),
s('veith',"From Munich. Twenty forty-seven, like you. My great-grandfather froze to death in Stalingrad. I grew up in his empty chair. The question on your screen that night was mine."),
s('veith',"The machine will not tell me where the door is. It only tells a man with a conscience. So I bring you. You always suffer, and you always tell me. You are my seventh."),
n("Six of me stood here. Six of me pressed Return, and forgot, and picked up the chalk again."),
{fx:'dim'},
{bg:'dhaka_dark',mus:'void',cam:'drift'},
{card:'Dhaka, 2047'},
n("No lights. No Hatirjheel. The country that was born in 1971 wasn't."),
n("যে দেশ আমায় জন্ম দিয়েছে, হায়, সে দেশের আজও জন্ম বাকি রয়।\n(The country that gave birth to me is itself still waiting to be born.)"),
n("I press play on the recorder."),
{rec:'silence'},
n("Nothing. There was never a boy in Barisal who lived long enough to be anyone's grandfather."),
s('sys',"> END OF BRANCH. RETURN?"),
n("Return, and I forget. That is how he keeps me. But the boy was holding the watch, and the boy remembers."),
{c:[{t:'Close your fist around the watch. Return.',r:[]}]},
{fx:'whiteout'}
]);

S.ch6=F([
{ch:9,title:'The Night Before',sub:'18 November 1942, 23:10'},
{bg:'bunker',mus:'heart',cam:'in'},
n("Chalk in my hand. The lamp hasn't finished swinging. Eleven seconds have passed."),
s('veith',"You've gone grey, Herr Junaid. What did you see?"),
n("Above the roof an engine goes over, low, on its way home. It's humming. She's alive. It hasn't happened."),
n("I remember. All of it. The drawer. The seven dark marks. He has no questions left, and he doesn't know that I know."),
n("He's right in front of me, and he's asking politely. For him, this is the last time too."),
{c:[
 {t:'Tell him the truth.',set:{path:'truth'},go:'truth'},
 {t:'Lie. Send the armour to the wrong place.',set:{path:'lie'},go:'lie'},
 {t:'Put down the chalk. "I don\'t know."',set:{path:'silence'},go:'silence'}]}
]);
S.truth=F([
n("I tell myself that knowing makes it different. I tell myself there'll be time, later, to be good. I expect the other six told themselves the same."),
s('junaid',"The north flank. And the south. Dawn."),
{fx:'boom'},
{bg:'after',mus:'void',cam:'drift'},
n("It isn't mistaken."),
n("You have seen this part already. It takes a year. Everyone is very kind to me."),
{bg:'archive',mus:'archive',cam:'in'},
n("On the last day I go down to the archive by myself and find the drawer. It isn't locked. Nobody imagined it would need to be."),
n("ORLOVA, VERA. One child, not hers. Beside it, a seventh notebook. Mine."),
n("The lights go off, row by row, all the way back. In the last of the light Dr Veith takes out a new one. He writes a number on the cover. Eight."),
{end:'victory'}
]);
S.lie=F([
n("You hum when you work. You stop when you lie. He asked her that on the telephone, a hundred years from now. So I look at the map, and I hum."),
s('junaid',"The centre. They'll come straight across the river, into the factories. Bring the armour in close. All of it."),
n("He watches my mouth. He's a scholar of language. He listens to the tune."),
{if:'veith>2',then:F([s('veith',"You're humming. Good. You only stop when you lie."),n("Shama's joke. He carried it across a century as a weapon. Tonight I hand it back to him, point first.")]),
 else:F([s('veith',"\u2026Very well. The centre."),n("He doesn't quite believe me. But I'm humming, and he paid a great deal of money to know what that means.")])},
{go:'pocket'}
]);
S.silence=F([
s('junaid',"I don't know."),
s('veith',"You always know. Six times you knew."),
n("He hears it a moment after I do. He has never said that number to me. Not in this room."),
s('junaid',"Six, Dr Veith?"),
n("His face goes very still. Then he takes my chalk away, as if it were a weapon. By morning I'm not an adviser any more. I'm a man in a hole with a borrowed blanket, like everyone else."),
{set:{demoted:1}},{go:'pocket'}
]);

S.pocket=F([
{ch:10,title:'The Cauldron',sub:'January 1943'},
{bg:'ruins_snow',mus:'winter',cam:'in'},
n("On the twenty-third the hands closed. A quarter of a million men inside. Thirty degrees below. The bread is two slices, then one, then a rumour."),
n("There was a seat for Dr Veith on a plane out. He gave it to a wounded colonel. Everyone called it noble. I know what he's really staying for. I keep my sleeve pulled down over it."),
{if:'kills',then:n("{kills}. I still have the number. I say it to each man I step over.")},
s('emil',"Professor. I can get the wireless working. I need an hour, and nobody shooting at me."),
{if:'emil>1',then:s('emil',"I stopped writing to her about sunsets, by the way. I wrote what I saw. I don't think they let it through. But I wrote it."),else:s('emil',"I keep writing to her. Nobody's collecting letters. I just like how it starts. \u201cDear Mama.\u201d")},
{c:[
 {t:'Go back to the cellar first.',set:{went:1,vera:1},r:F([
   {game:'cross2'},
   {bg:'cellar',mus:'cellar',cam:'in'},
   s('vera',"You again. The lost one."),
   {if:'bread',then:n("Misha is wearing my gloves. They come up to his elbows."),else:n("Misha doesn't look up. He is playing the eleven keys, and there are only nine now.")},
   s('vera',"When your people are gone there'll be soldiers here. Ours. They won't ask what you meant."),
   s('junaid',"I know."),
   s('vera',"There's a crossing below the mill. The ice will hold one person, or two thin ones. I'm not saying it to you. I'm saying it to the piano.")])},
 {t:'Stay with Emil and the wireless.',set:{emil:1},r:F([n("We sit with our backs against the set, because it's the only warm thing in the city.")])}]},
s('emil',"There's something I have to show you. Dr Veith gave it to me in July."),
n("A photograph. Me, at my desk in Dhaka. On the back, in neat ink: Arrives ninth of August. Hums. Keep him alive."),
s('junaid',"You knew. From the first day, in that trench."),
s('emil',"One week of leave for every month you lived. That was the price. I never took it, Professor. I want you to know that. I never took one day."),
{c:[
 {t:'"You called me Professor."',set:{emil:1},r:F([s('emil',"I know. I lay awake all that night, hoping you hadn't noticed."),n("He burns the photograph to warm the batteries. It's the first warm thing either of us has done for days.")])},
 {t:'Say nothing. Hold out your hand for the photograph.',r:F([n("My own face, a hundred years away, looking up as if somebody had just come into the room. Somebody had.")])}]},
{watch:'misha',intro:"One question about Misha. He never told us his last name. The archive may still know him.",
 a:"UNKNOWN BOY, called MISHA. Children's home No. 4, spring 1943. Later: pianist."},
{if:'vera>3',then:F([n("Before I leave, Vera puts a folded page in my pocket. Names. The staircase, the school, the street. Forty-one of them, in small, careful handwriting."),s('vera',"You have a wireless. We don't."),{set:{names:1}}]),
 else:F([n("On a wall by the tram someone has scratched names with a nail. Forty-one of them. I copy them all into the notebook, until I can't feel the pencil."),{set:{names:1}}])},
{card:'30 January 1943'},
s('emil',"Now. Everyone's listening to Berlin tonight. Keep them off me, Professor. One hour."),
{battle:'cauldron'},
{bg:'dugout',mus:'radio',cam:'in'},
s('sysr',"Junaid, it's me. I've found the way home. The light that dropped me left a hole in the sky, above the field where my great-grandfather died. It's still open. When this is over, get to the river ice. I'll come for you."),
n("She doesn't wait for an answer. The engine hums until I can't tell it from the wires."),
n("Berlin is broadcasting speeches. For one hour every loudspeaker in the Reich is listening to itself."),
s('emil',"So nobody's listening to us. I can give you the short wave. All of it. Who do you want?"),
n("I think of a boy in Barisal, in a year when the boats have been taken and the rice is going. I know what's coming to him. It's written down. But he isn't. Not yet."),
{game:'radio'},
s('emil',"That's\u2026 is that India? How is that India? The sky must be made of glass tonight."),
{bg:'barisal',mus:'song',cam:'drift'},
{card:'Barisal, Bengal. The same moment.'},
n("A schoolmaster has left his radio on a tea stall. A boy of seven, very thin, puts his ear against it, because it is speaking his language from a place he can't picture."),
{bg:'dugout',mus:'radio',cam:'in'},
s('junaid',"এই কথাগুলো আমার নয়। আমি শুধু সপ্তম কণ্ঠ।\n(These words are not mine. I am only the seventh voice.)"),
n("And then I understand. The voice from Stalingrad, that nobody could ever name. All my life I've wanted to know who he was. Emil is holding out the microphone to him."),
n("Six of me never got this far. Six voices, and not one of them ever left that bunker."),
n("I read the forty-one names. Then the village with sixteen chimneys, and the date."),
{if:'drew',then:n("I still have the drawing. I describe it, line by line. Sixteen lines."),else:n("I don't know the village's name. I say that too.")},
n("Then I do the only useful thing I've ever done with a poem. I put a warning in it, and I sing."),
{song:1},
n("Two lines left. The red light is still on. Emil is holding the wires together with his bare hands."),
n("The song has always ended the same way: \u201cআমি দূরের মানুষ, নাম বলি না।\u201d I am a man from far away. I do not say my name."),
{c:[
 {t:'Say your name.',set:{name:1},r:F([
   s('junaid',"আমার নাম আদল্ফ জুনাইদ।\n(My name is Adolf Junaid.)"),
   n("All of it. The whole slammed door. It goes out over the front, over the mountains, over the sea."),
   s('emil',"They'll have heard that. Everyone will have heard that. They'll be here in minutes.")])},
 {t:'Keep it.',set:{name:0},r:F([
   n("I sing the last line the way it has always been sung. The set goes quiet."),
   s('emil',"You didn't say who you were."),
   s('junaid',"They'll know somebody was here. That's enough to be getting on with.")])}]},
{bg:'dugout2',mus:'dread',cam:'in'},
s('veith',"That was very moving. Now give me the watch."),
s('emil',"He's got a pistol, Professor."),
s('veith',"Mine is finished. Yours still has a light in it. One is enough. We go back to the map, you and I. And this time I will not let you hold anything."),
{c:[
 {t:'Ask the watch one last question. "How does Konrad Veith die?"',set:{vw:1},r:F([
   {spend:1},
   s('sys',"> VEITH, KONRAD. BORN 2003. KILLED, STALINGRAD POCKET, 30 JANUARY 1943."),
   n("The answers are always true. And once you've read one, nothing you do can change it. He knows that. He paid for it."),
   n("He reads it upside down, across the wireless. I watch him look at the date."),
   s('veith',"What time is it?"),
   {fx:'boom'},
   n("The shell comes through the roof as if it had been told where to go.")])},
 {t:'Smash the watch.',set:{vs:1},r:F([
   n("It takes three blows with the butt of a rifle. Every question I never asked goes out at once."),
   s('veith',"Do you understand what you've done? Nobody will ever stand at that map again. Nobody can put it right."),
   s('junaid',"Good. Nobody else ever got to do it twice."),
   {fx:'boom'},
   n("The next shell brings the roof down on his side of the room. He was still looking at the pieces.")])},
 {t:'Look at Emil.',if:'emil>1',set:{ve:1},r:F([
   s('emil',"Dr Veith. About that leave you owe me."),
   {sfx:'shot'},
   n("One shot, very loud, in a very small room. Emil puts the pistol down on the wireless as carefully as an egg."),
   s('emil',"I'd like that not to be in the letter.")])}]},
{fx:'boom'},
{bg:'steppe',mus:'winter',cam:'drift'},
{card:'2 February 1943'},
n("It ends the way I always knew it would. The quiet is so large that it has weather in it."),
{if:'k_emil',then:n("Emil went back for the batteries. I had already read the line. I shouted anyway. You always shout anyway."),
 else:{if:'emil>1',then:F([n("At the crossroads the column goes left. I give Emil my coat, which fits him, and Vera's words, which might save him."),s('emil',"What do I tell them if they ask who I am?"),s('junaid',"Tell them what you saw. Start with \u201cDear Mama.\u201d"),{set:{emilL:1}}]),
 else:n("I lose Emil somewhere in the column, between one telegraph pole and the next. I look for him in every face for eleven kilometres.")}},
n("I leave the road where the ice begins. I've got a notebook and somebody else's song. Behind me a very long line of men is walking into the white, and nobody is counting them, so I do."),
n("Then I hear an engine, very low over the river. It's humming."),
{bg:'ice',mus:'song',cam:'in'},
s('shama',"You look terrible. Get in."),
s('junaid',"It has one seat."),
s('shama',"Then I'll lie behind it and do the sums, and you'll fly. The hole is at three thousand metres. It's closing. Up, Junaid. Home is up."),
{battle:'home'},
{fx:'whiteout'},
n("At the top of the sky there's a place where the air hums back. We fly into it. A hundred and five years, in the time it takes to blink. This time I don't let go of her hand."),
{end:'auto'}
]);

S.epi_name=F([
{bg:'museum',mus:'song',cam:'in'},
{card:'Dhaka, 2047'},
n("A small exhibition on the second floor. Hardly anybody comes on weekdays."),
n("But we've come, the two of us, straight from the light, with snow still on our boots."),
n("Nobody ever saw the man's face. The painter had to guess. He guessed very well."),
n("A girl stops in front of the portrait and reads the label aloud. She gets as far as the first name, and turns to Shama."),
s('girl',"Like\u2026 Hitler?"),
n("In the corner, an old recording is playing. A man coughs, laughs, and speaks."),
{rec:'karim'},
s('karim',"ওই আদল্ফ না রে। আরেকজন ছিল।"),
s('karim',"Not that Adolf. There was another one. He sang to me on the radio when I was hungry. He told us to hide the rice. So when my grandson was born\u2026"),
n("The girl looks at the portrait again, for rather longer this time. Then she looks at me."),
n("All my life I thought he was remembering a stranger."),
s('shama',"So that's who you were named after."),
s('junaid',"Yes. Me.")
]);
S.epi_quiet=F([
{bg:'museum',mus:'song',cam:'in'},
{card:'Dhaka, 2047'},
n("A small exhibition on the second floor. Hardly anybody comes on weekdays."),
n("Nobody ever saw the man's face. The painter had to guess. He guessed very well."),
n("Under the portrait the label says: UNKNOWN. Broadcast from the Stalingrad pocket, 30 January 1943. Forty-one names, one song, no signature."),
s('girl',"Who was he?"),
s('shama',"Nobody knows. People wrote in from all over Bengal, afterwards. They only remembered the voice."),
n("She isn't humming when she says it."),
n("The man beside her has snow on his boots. He is reading the label for the third time. When the guard asks him his name, he has to think about it."),
s('junaid',"Karim. It's Karim. I was named after my grandfather.")
]);
window.STORY=S;
window.PEOPLE={
 junaid:{name:'Adolf Junaid',img:'junaid'},veith:{name:'Dr Konrad Veith',img:'veith'},hitler:{name:'Adolf Hitler'},emil:{name:'Emil Brandt',img:'emil'},vera:{name:'Vera Orlova',img:'vera'},misha:{name:'Misha'},shama:{name:'Shama Braun',img:'shama'},
 karim:{name:'Karim, on an old recording'},sys:{name:'CHRONOS'},sysr:{name:'Shama Braun, on the radio'},girl:{name:'A schoolgirl'}};
window.ENDINGS={
 victory:{t:'The Victory',d:'You broke the Soviet Union. You were the seventh of you to do it.',q:'Every branch of history has an archive. This is yours.'},
 name:{t:'The Name',d:'You said it out loud, and a hungry boy in Barisal remembered.',q:'Not that Adolf. There was another one.'},
 silence:{t:'The Silence',d:'You left no name. Somebody was there. That was enough.',q:'Forty-one names, one song, no signature.'}};
window.SONG=[
["মাঝি, নাও রাখিস তুই কাশের বনে,","Boatman, keep your boat among the reeds,"],
["ঘাটে যেন কেউ না দেখে তারে।","let no one see it at the landing."],
["ধানের গোলা খালি করিস না মা,","Mother, do not empty the rice store,"],
["টাকায় কভু পেট ভরে না শোন।","money never filled a stomach."],
["বীজের ধান মাটির নিচে রাখিস,","Keep the seed rice under the earth,"],
["মাটি রাখে মায়ের মতন মন।","the earth has a heart like a mother's."]];
})();
