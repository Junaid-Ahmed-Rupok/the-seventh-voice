/* The Seventh Voice: Stalingrad. Story script.
   Commands: ch card bg cine n(arration) s(peech) c(hoice) look game battle watch if go set mus sfx fx rec end */
(function(){
const n=(...t)=>t.map(x=>({n:x})), s=(w,...t)=>t.map(x=>({s:w,t:x})), F=a=>a.flat(Infinity);
const S={};
S.prologue=F([
{cine:1},{bg:'title',mus:'war',cam:'in',d:.1},
n("Stalingrad. Nearly two million people were killed, wounded or captured for this city.","I know how it ends. I was born fifty-six years after it.","They made me fight in it anyway."),
{cine:0},{fx:'dim'},
{ch:0,title:'The Question',sub:'Dhaka, 2047'},
{bg:'dhaka',mus:'rain',cam:'in'},
n("Rain over Hatirjheel. Past two in the morning. Just me and the machine."),
{look:[
 {x:.24,y:.47,l:'The Char Alo file',d:["In 2044 my model decided where the rescue boats would go. It left out one island. 312 people.","The inquiry cleared me. I never did."]},
 {x:.13,y:.2,l:'CHRONOS',d:["You ask it one thing: what if? It doesn't guess. It computes the world again, with one thing changed."]},
 {x:.36,y:.79,l:'Notebook',d:["যে দেশ আমায় জন্ম দিয়েছে, হায়, সে দেশের আজও জন্ম বাকি রয়।\n(The country that gave birth to me is itself still waiting to be born.)"]}
],need:1,prompt:'Look around the lab'},
s('shama',"You're still working?"),
s('junaid',"একটা সমস্যার সমাধান না করে ঘুমাতে পারি না।\n(I can't sleep until a problem is solved.)"),
{c:[{t:'"It\'s the old one. Char Alo."',set:{honest:1},r:F([s('shama',"Junaid. The inquiry said you were right."),s('junaid',"I was right. That's what's wrong with it.")])},
    {t:'"Just calibration."',r:F([s('shama',"You hum when you work. You stop when you lie."),n("I had stopped humming.")])}]},
n("One recording of my grandfather survives. He chose my name. Nobody ever understood why."),
{rec:'karim'},
s('karim',"ওই আদল্ফ না রে। আরেকজন ছিল।\n(Not that Adolf. There was another one.)"),
{fx:'power'},
s('sys',"> WHAT IF I HAD CHOSEN DIFFERENTLY"),
n("The screens fill with dates that are not mine."),
{fx:'whiteout'}
]);

S.ch1=F([
{ch:1,title:'The Price of a Prophet',sub:'Berlin, August 1942'},
{bg:'office',mus:'dread',cam:'in'},
n("Eleven days in a cell. On the twelfth I tried to buy my life. I told them what would happen at Dieppe. Four days later, it happened."),
s('veith',"Dr Konrad Veith. Please, don't stand like a prisoner. You had the day, the beaches, the number of tanks. How?"),
{c:[
 {t:'"I\'m a mathematician. I see patterns."',set:{veith:1},r:F([s('veith',"Patterns have error bars, Herr Junaid. You had none. That is memory.")])},
 {t:'"I read it in a history book."',set:{veith:2},r:F([s('veith',"Do you know, I almost believe you. You look at us the way one looks at a photograph.")])},
 {t:'Say nothing.',r:F([s('veith',"Good. The first honest answer I have had this week.")])}]},
s('veith',"The first name on your papers. Is it a joke?"),
s('junaid',"My grandfather's. Nobody ever understood it."),
s('veith',"Somebody has heard about it. He would like to see the man it belongs to. Tonight."),
{c:[
 {t:'"And if I refuse?"',r:F([s('veith',"Nobody has ever found out.")])},
 {t:'"Who?"',r:F([n("He straightens his tie. I have never seen a frightened man do anything so slowly.")])}]}
]);

S.wolf=F([
{ch:2,title:'The Forest',sub:'Near Vinnytsia, Ukraine, 02:00'},
{cine:1},
{bg:'wolf_yard',mus:'dread',cam:'push',d:.1},
n("Fourteen hundred kilometres by air. A forest with no birds in it."),
s('veith',"Don't offer your hand. Don't correct him. Don't look at the left arm."),
{bg:'wolf_hall',mus:'dread',cam:'push',d:.1},
n("Forty-one steps. I count them, because it's the only thing in here that belongs to me."),
{fx:'heart'},
{bg:'wolf_room',mus:'heart',cam:'push',d:.1},
n("He doesn't turn around. Nobody at the table is breathing properly."),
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
n("The shadow on the wall doesn't move. The man in front of it does, a little, like something under a cloth."),
s('hitler',"He has seen the war in a book. Give him a rifle. Let him see it from a trench."),
s('hitler',"If he is a prophet, he will live."),
n("I expected a monster. It was a tired man who wouldn't turn round, and everyone in the room was helping him."),
{fx:'dim'},
{cine:0}
]);

S.ch2=F([
{ch:3,title:'The Front',sub:'East of the Don, September 1942'},
{bg:'train',mus:'train',cam:'drift'},
s('emil',"Emil Brandt. Radio. They say you're a professor. Of what?"),
s('junaid',"Of being wrong very accurately."),
s('emil',"Ha. You'll fit in."),
n("Something orange is moving along the horizon. Emil turns his face to the wall. He has done this before."),
{look:[
 {x:.46,y:.44,l:'Look out of the window',set:{looked:1},d:["A village. Sixteen chimneys, still standing. Nothing else is.","There's no fighting here. This was done afterwards, by people with time."]},
 {x:.48,y:.77,l:'Emil\'s letter',set:{emil:1},d:["\u201cDear Mama, the land is very flat and the sunsets are red.\u201d The sunset was two hours ago."]}
],need:1,prompt:'The train slows down'},
{c:[
 {t:'"Emil. Look at it."',if:'looked',set:{emil:1,emilsaw:1},r:F([s('emil',"They told us partisans."),s('junaid',"Do partisans live in all sixteen?")])},
 {t:'Draw the chimneys.',set:{drew:1},r:F([n("Sixteen lines and the date. Somebody should have the date.")])},
 {t:'Say nothing.',r:F([n("It feels like kindness. It is the same kind I showed at Char Alo.")])}]},
{watch:'emil',intro:"One question about Emil Brandt. The answer is always true, and once I've read it, nothing I do can change it.",
 a:"BRANDT, EMIL. Signals. Missing, Stalingrad pocket, January 1943. No further record."},
s('emil',"Take the rifle, Professor. They don't ask."),
{battle:'ridge'},
{bg:'ridge',mus:'winter',cam:'drift'},
{if:'kills',then:n("I counted. I can't not. {kills} of them, by me.")},
s('emil',"First one's the worst. That's what they told me. It isn't true.")
]);

S.ch3=F([
{ch:4,title:'The City',sub:'Stalingrad, October 1942'},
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
{watch:'vera',intro:"One question about Vera Orlova. True, and final.",
 a:"ORLOVA, VERA. Teacher of music. Listed among the living, Stalingrad district, March 1943."},
{c:[
 {t:'Leave them the bread and your gloves.',set:{vera:1,bread:1,misha:1},r:F([n("Emil puts his chocolate on the piano, squarely in the middle, like a man paying a bill.")])},
 {t:'Leave nothing, and forget the door.',r:F([n("It's the safest thing. I tell myself that all the way to the bunker.")])}]}
]);

S.ch4=F([
{ch:5,title:'The Map',sub:'Sixth Army sector, 18 November 1942'},
{bg:'bunker',mus:'dread',cam:'in'},
s('veith',"You lived. He was pleased. Now earn it. The army has said three more days for sixty days. How does it end?"),
n("They're all looking at the middle. I pick up the chalk."),
{game:'map'},
n("Two thin lines of frozen men, with nothing behind them. One bridge. At dawn a million soldiers will come out of the fog and close on it like a pair of hands."),
n("And I can see the answer. Move the armour tonight. Let them come, and shut the door behind them. The Soviet Union would not lose a battle. It would lose the war."),
s('veith',"You've stopped humming."),
{fx:'heart'},
s('sys',"> WHAT IF"),
n("CHRONOS doesn't show you a picture. It makes you live there."),
{c:[{t:'Ask it. "What if I tell them?"',set:{whatif:1},r:[]}]},{spend:1},
{fx:'whiteout'}
]);

S.ch5=F([
{ch:6,title:'The Winter We Won',sub:'What if'},
{bg:'bunker',mus:'dread',cam:'in'},
s('junaid',"From the north, here, and the south, here. The nineteenth, at dawn. Move everything you have."),
s('veith',"Then you'll want to be there. I've found you a tank."),
{battle:'armour'},
{bg:'after',mus:'victory',cam:'in'},
n("By December there is no Don Front. The city falls on a Sunday. It burns for three days."),
s('emil',"They say you did this. The whole army's talking about it."),
{c:[
 {t:'"I moved some arrows."',r:F([s('emil',"That's what Dr Veith said you'd say. He was so proud.")])},
 {t:'"How many, Emil?"',set:{asked:1},r:F([s('emil',"How many what?"),n("Then he understands. He looks at the fire.")])}]},
n("Moscow in May. The Soviet Union ends on a Tuesday, in a railway car, with a borrowed pen. Everyone uses my first name now. They say it warmly."),
{bg:'archive',mus:'archive',cam:'in'},
{card:'Four months later'},
s('veith',"You asked what happens next. Nobody asks that. Come, it's your work as much as anyone's."),
{look:[
 {x:.75,y:.86,l:'The card box',d:["A punched card for each household. Column nine is a single hole: FEED, or DO NOT FEED."]},
 {x:.53,y:.9,l:'The plan',d:["Typed in 1941, before the first shot. It needed only one thing: that we should win. It has a number in it. Thirty million."]},
 {x:.4,y:.95,l:'A list on top',set:{list:1},d:["ORLOVA, VERA. Music teacher. Column nine.","Under her name, in another hand: one child, not hers."]}
],need:2,prompt:'Look at what you won'},
{c:[
 {t:'"I didn\'t know."',r:F([s('veith',"Of course you did. You've been counting since September.")])},
 {t:'"Take her name off."',set:{vera:1},r:F([s('veith',"My dear Adolf. It isn't a list of names. It's a list of everyone.")])},
 {t:'Tear up the card.',set:{tore:1},r:F([n("It makes a very small sound. Veith opens a drawer and shows me the duplicate.")])}]},
{fx:'dim'},
{bg:'dhaka_dark',mus:'void',cam:'drift'},
{card:'Dhaka, 2047'},
n("No lights. No Hatirjheel. The country that was born in 1971 wasn't. I press play on the recorder."),
{rec:'silence'},
n("Nothing. There was never a boy in Barisal who lived long enough to be anyone's grandfather."),
s('sys',"> END OF BRANCH. RETURN?"),
{c:[{t:'Return.',r:[]}]},
{fx:'whiteout'}
]);

S.ch6=F([
{ch:7,title:'The Night Before',sub:'18 November 1942, 23:10'},
{bg:'bunker',mus:'heart',cam:'in'},
n("Chalk in my hand. The lamp hasn't finished swinging. Eleven seconds have passed."),
s('veith',"You've gone grey, Herr Junaid. What did you see?"),
n("He's right in front of me, and he's asking politely. This time nobody can tell me what happens if."),
{c:[
 {t:'Tell him the truth.',set:{path:'truth'},go:'truth'},
 {t:'Lie. Send the armour to the wrong place.',set:{path:'lie'},go:'lie'},
 {t:'Put down the chalk. "I don\'t know."',set:{path:'silence'},go:'silence'}]}
]);
S.truth=F([
n("I tell myself the machine might be mistaken. I tell myself there'll be time, later, to be good."),
s('junaid',"The north flank. And the south. Dawn."),
{fx:'boom'},
{bg:'after',mus:'void',cam:'drift'},
n("It isn't mistaken."),
n("You have seen this part already. It takes four months. Everyone is very kind to me."),
{bg:'archive',mus:'archive',cam:'in'},
n("On the last day I go down to the archive by myself and find the drawer. It isn't locked. Nobody imagined it would need to be."),
n("ORLOVA, VERA. One child, not hers. I hold the card until the lights go off, row by row, all the way back."),
{end:'victory'}
]);
S.lie=F([
n("I look at the map, and I hum."),
s('junaid',"The centre. They'll come straight across the river, into the factories. Bring the armour in close. All of it."),
n("He watches my mouth. He's a scholar of language. He listens to the tune."),
{if:'veith>2',then:F([s('veith',"You're humming. Good. You only stop when you lie."),n("I taught him that myself, one clever answer at a time. Tonight it saves two hundred thousand people from my help.")]),
 else:F([s('veith',"\u2026Very well. The centre."),n("He doesn't quite believe me. He does it anyway. Men like him can forgive anything except having waited too long.")])},
{go:'pocket'}
]);
S.silence=F([
s('junaid',"I don't know."),
s('veith',"You always know."),
s('junaid',"I know. I'm learning not to."),
n("He takes my chalk away as if it were a weapon. By morning I'm not an adviser any more. I'm a man in a hole with a borrowed blanket, like everyone else."),
{set:{demoted:1}},{go:'pocket'}
]);

S.pocket=F([
{ch:8,title:'The Cauldron',sub:'January 1943'},
{bg:'ruins_snow',mus:'winter',cam:'in'},
n("On the twenty-third the hands closed. A quarter of a million men inside. Thirty degrees below. The bread is two slices, then one, then a rumour."),
{if:'demoted',else:n("Veith flew out on the second of December. He shook my hand first. He said the next plane would have a seat for me. He may even have believed it.")},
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
{watch:'misha',intro:"One question about Misha. He never told us his last name. The archive may still know him.",
 a:"UNKNOWN BOY, called MISHA. Children's home No. 4, spring 1943. Later: pianist."},
{if:'vera>3',then:F([n("Before I leave, Vera puts a folded page in my pocket. Names. The staircase, the school, the street. Forty-one of them, in small, careful handwriting."),s('vera',"You have a wireless. We don't."),{set:{names:1}}]),
 else:F([n("On a wall by the tram someone has scratched names with a nail. Forty-one of them. I copy them all into the notebook, until I can't feel the pencil."),{set:{names:1}}])},
{card:'30 January 1943'},
s('emil',"Now. Everyone's listening to Berlin tonight. Keep them off me, Professor. One hour."),
{battle:'cauldron'},
{bg:'dugout',mus:'radio',cam:'in'},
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
{fx:'boom'},
{bg:'steppe',mus:'winter',cam:'drift'},
{card:'2 February 1943'},
n("It ends the way I always knew it would. The quiet is so large that it has weather in it."),
{if:'k_emil',then:n("Emil went back for the batteries. I had already read the line. I shouted anyway. You always shout anyway."),
 else:{if:'emil>1',then:F([n("At the crossroads the column goes left. I give Emil my coat, which fits him, and Vera's words, which might save him."),s('emil',"What do I tell them if they ask who I am?"),s('junaid',"Tell them what you saw. Start with \u201cDear Mama.\u201d"),{set:{emilL:1}}]),
 else:n("I lose Emil somewhere in the column, between one telegraph pole and the next. I look for him in every face for eleven kilometres.")}},
n("I leave the road where the ice begins. I've got a notebook, a dead watch and somebody else's song. Behind me a very long line of men is walking into the white, and nobody is counting them, so I do."),
{end:'auto'}
]);

S.epi_name=F([
{bg:'museum',mus:'song',cam:'in'},
{card:'Dhaka, 2047'},
n("A small exhibition on the second floor. Hardly anybody comes on weekdays."),
n("A girl stops in front of a portrait and reads the label aloud. She gets as far as the first name, and turns to her teacher."),
s('girl',"Like\u2026 Hitler?"),
n("In the corner, an old recording is playing. A man coughs, laughs, and speaks."),
{rec:'karim'},
s('karim',"ওই আদল্ফ না রে। আরেকজন ছিল।"),
s('karim',"Not that Adolf. There was another one. He sang to me on the radio when I was hungry. He told us to hide the rice. So when my grandson was born\u2026"),
n("The girl looks at the portrait again, for rather longer this time.")
]);
S.epi_quiet=F([
{bg:'museum',mus:'song',cam:'in'},
{card:'Dhaka, 2047'},
n("A small exhibition on the second floor. Hardly anybody comes on weekdays."),
n("Under the portrait the label says: UNKNOWN. Broadcast from the Stalingrad pocket, 30 January 1943. Forty-one names, one song, no signature."),
s('girl',"Who was he?"),
s('teacher',"Nobody knows. People wrote in from all over Bengal, afterwards. They only remembered the voice."),
n("At the back of the room a man with a thick fringe and a badly hemmed coat is reading the label for the third time. When the guard asks him his name, he thinks about it."),
s('junaid',"Karim. It's Karim. I was named after my grandfather.")
]);
window.STORY=S;
window.PEOPLE={
 junaid:{name:'Junaid',img:'junaid'},veith:{name:'Dr Konrad Veith',img:'veith'},hitler:{name:'Adolf Hitler'},emil:{name:'Emil Brandt',img:'emil'},vera:{name:'Vera Orlova',img:'vera'},shama:{name:'Shama',img:'shama'},
 karim:{name:'Karim, on an old recording'},sys:{name:'CHRONOS'},girl:{name:'A schoolgirl'},teacher:{name:'Her teacher'}};
window.ENDINGS={
 victory:{t:'The Victory',d:'You broke the Soviet Union. You were right about everything.',q:'Every branch of history has an archive. This is yours.'},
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
