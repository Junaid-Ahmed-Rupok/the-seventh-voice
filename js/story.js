/* The Seventh Voice: Stalingrad. Story script.
   Commands: ch card bg n(arration) s(peech) c(hoice) look game watch if go set mus sfx fx rec end */
(function(){
const n=(...t)=>t.map(x=>({n:x})), s=(w,...t)=>t.map(x=>({s:w,t:x})), F=a=>a.flat(Infinity);
const S={};
S.prologue=F([
{ch:0,title:'The Question',sub:'Dhaka, 2047'},
{bg:'dhaka',mus:'rain',cam:'in'},
n("Rain over Hatirjheel. Past two in the morning. The whole building has gone home except me and the machine."),
{look:[
 {x:.36,y:.79,l:'Notebook',d:["A poem with one line missing. It has been missing for three years.","যে দেশ আমায় জন্ম দিয়েছে, হায়, সে দেশের আজও জন্ম বাকি রয়।","\u201cThe country that gave birth to me is itself still waiting to be born.\u201d I don't know why I wrote that."]},
 {x:.24,y:.47,l:'The Char Alo file',d:["In 2044 my model decided where the rescue boats would go. It was the most accurate model in the country.","It ranked one river island just below the line. Char Alo. No boats went.","312 people. The inquiry cleared me. I have never forgiven it."]},
 {x:.13,y:.2,l:'CHRONOS',d:["You ask it one thing: what would have happened if?","It doesn't guess. It computes the world again, with one thing changed."]},
 {x:.655,y:.86,l:'Watch',d:["CHRONOS on a strap. An offline copy of every archive we have, and enough charge for seven questions."]}
],need:2,prompt:'Look around the lab'},
s('tahmina',"You're still working?"),
s('junaid',"একটা সমস্যার সমাধান না করে ঘুমাতে পারি না।\n(I can't sleep until a problem is solved.)"),
s('tahmina',"Which problem?"),
{c:[{t:'"The old one."',set:{honest:1},r:F([s('tahmina',"Char Alo. Junaid, the inquiry said you were right."),s('junaid',"I was right. That's what's wrong with it.")])},
    {t:'"Just calibration."',r:F([s('tahmina',"You hum when you work. You stop when you lie."),n("I had stopped humming.")])}]},
n("She leaves. I play the only recording I have of my grandfather. He was seven in the famine year. He chose my name, and nobody ever got a clear answer about why."),
{rec:'karim'},
s('karim',"ওই আদল্ফ না রে। আরেকজন ছিল।\n(Not that Adolf. There was another one.)"),
n("Adolf Junaid. A name like a slammed door. I have spent thirty-five years saying only the second half of it."),
n("I turn to the machine and type the question I built it to answer."),
{fx:'power'},
s('sys',"> WHAT IF I HAD CHOSEN DIFFERENTLY"),
n("The countdown starts at a number that makes no sense. The screens fill with dates that are not mine."),
{fx:'whiteout'},
n("Then birds.")
]);

S.ch1=F([
{ch:1,title:'The Price of a Prophet',sub:'Berlin, August 1942'},
{bg:'office',mus:'dread',cam:'in'},
n("They found me on a road in a coat no tailor could explain, carrying papers from a country that would not exist for another twenty-nine years."),
n("Eleven days in a cell. On the twelfth, frightened and stupid, I tried to buy my life. I told them what would happen at Dieppe. Four days later, it happened."),
n("That is how I came to be in this room."),
{look:[
 {x:.47,y:.42,l:'The man by the window',d:["He has not sat down. He wants me to notice that he's in no hurry."]},
 {x:.32,y:.655,l:'Telephone',d:["It rang once when I came in. He let it ring. Somebody important was made to wait, for my benefit."]},
 {x:.5,y:.68,l:'Papers',d:["My notebook, page by page, photographed. Beside the Bengali, someone has pencilled: NOT A CIPHER?"]},
 {x:.16,y:.3,l:'Windows',d:["Berlin in August. Trams, linden trees, a woman laughing. The worst places never look like it from upstairs."]}
],need:2,prompt:'Study the room'},
s('veith',"Dr Konrad Veith. I studied languages, before all this. Yours is beautiful. Please, don't stand like a prisoner."),
s('veith',"You told a policeman about Dieppe. You had the day, the beaches, the number of tanks. How?"),
{c:[
 {t:'"I\'m a mathematician. I see patterns."',set:{veith:1},r:F([s('veith',"Patterns have error bars, Herr Junaid. You had none. That isn't mathematics. That is memory.")])},
 {t:'"I read it in a history book."',set:{veith:2},r:F([n("The truth, dressed as insolence. He looks at me for a long time."),s('veith',"Do you know, I almost believe you. It would explain why you look at us the way one looks at a photograph.")])},
 {t:'Say nothing.',r:F([s('veith',"Good. Silence is the first honest answer I have had this week.")])}]},
s('veith',"The Sixth Army is about to reach the Volga. The city there carries Stalin's name, so everyone has stopped thinking. I would like someone who hasn't."),
s('veith',"I'm sending you to look at it. You will tell me how it ends."),
n("I know how it ends. In November the ring closes. In February the last of them come out of the cellars with their hands up. Ninety-one thousand. About six thousand will ever see home."),
n("I know something else. I know the one move that would have stopped it."),
{c:[
 {t:'"And if I refuse?"',r:F([s('veith',"Then you are a man with no country, no papers and no use. I'd be sorry. I would sign it anyway.")])},
 {t:'"What do I get?"',set:{veith:1},r:F([s('veith',"There. A businessman too. You get to be alive, and you get to be right. Most people settle for one.")])}]},
s('veith',"One more thing. The first name on your papers. Is it a joke?"),
s('junaid',"My grandfather's. Nobody ever understood it."),
n("He smiles at that. It is the smile of a man who has found a handle.")
]);

S.ch2=F([
{ch:2,title:'The Window',sub:'East of the Don, September 1942'},
{bg:'train',mus:'train',cam:'drift'},
n("Four days on the train. The boy opposite is nineteen. Emil Brandt, radio operator. He writes to his mother every evening and reads me the parts about food."),
s('emil',"They say you're a professor. Of what?"),
s('junaid',"Of being wrong very accurately."),
s('emil',"Ha. You'll fit in."),
n("Outside, something orange is moving along the horizon. Emil has turned his face to the wall. He has done this before."),
{look:[
 {x:.46,y:.44,l:'Look out of the window',set:{looked:1},d:["A village. The chimneys are brick, so they're still standing. Nothing else is.","I count them. I can't help it. Sixteen chimneys. Sixteen kitchens.","There is no fighting here. There hasn't been any for weeks. This was done afterwards, by people with time."]},
 {x:.48,y:.77,l:'Emil\'s letter',set:{emil:1},d:["\u201cDear Mama, the land is very flat and the sunsets are red.\u201d","The sunset was two hours ago."]},
 {x:.97,y:.72,l:'The guard',d:["He's asleep, or he has learned how to look asleep."]}
],need:1,prompt:'The train slows down'},
{c:[
 {t:'"Emil. Look at it."',if:'looked',set:{emil:1,emilsaw:1},r:F([n("He looks. It takes a while."),s('emil',"They told us partisans."),s('junaid',"Do partisans live in all sixteen?"),n("He doesn't write to his mother that night.")])},
 {t:'Let him keep his face to the wall.',r:F([n("I say nothing. It feels like kindness. It is the same kind I showed at Char Alo.")])},
 {t:'Draw the chimneys.',set:{drew:1},r:F([n("Sixteen lines on a page. I put the date beside them. Somebody should have the date."),s('emil',"You could be shot for that."),s('junaid',"Then don't tell your mother.")])}]},
n("The watch is warm against my wrist. Seven small marks around the dial. It knows what becomes of everyone who left a trace."),
{watch:'emil',intro:"One question about Emil Brandt. The answer is always true, and once I've read it, nothing I do can change it.",
 a:"BRANDT, EMIL. Signals. Missing, Stalingrad pocket, January 1943. No further record."},
n("The train begins to move again. The orange light slides off the ceiling, slowly, like something being pulled away.")
]);

S.ch3=F([
{ch:3,title:'The City',sub:'Stalingrad, October 1942'},
{bg:'ruins_day',mus:'war',cam:'in'},
n("You smell it an hour before you see it."),
n("On the twenty-third of August they bombed it from the air all day. It was full of people. Nobody had been told to leave."),
s('emil',"The staff bunker's past the tram. Two hundred metres. There's a sniper in the tall building, so it takes an hour."),
s('emil',"Don't run when it's quiet. Run when it's loud. When the smoke thins, be a stone."),
{game:'cross'},
n("We fall through a doorway and land in the dark. Emil is laughing without any sound. His hands won't stop."),
{if:'hits',then:n("There's a neat hole through the shoulder of my coat. It went through the empty part. The coat was made for a taller man.")},
{fx:'boom'},
n("The street we crossed is no longer there. Neither is the doorway. We're under the building, and there is a light down here."),
{bg:'cellar',mus:'cellar',cam:'in'},
n("A stove made from an oil drum. A piano. And a woman holding a kitchen knife as if she's tired of it."),
s('vera',"Немцы?\n(Germans?)"),
n("Emil has a rifle. He seems to have forgotten."),
{c:[
 {t:'Put your hands where she can see them.',set:{vera:1},r:F([s('junaid',"Not me. I'm from\u2026 further away."),n("She looks at my face, my coat, my height. Something in her shoulders comes down a centimetre."),s('vera',"You're lost, then."),s('junaid',"You have no idea.")])},
 {t:'Step between Emil and the child.',set:{vera:2},r:F([n("There's a boy behind the piano. I move before I've thought, which almost never happens."),s('vera',"Hm."),n("She puts the knife down. Not far.")])},
 {t:'"We\'ll leave as soon as it\'s quiet."',r:F([s('vera',"It's been quiet twice since August.")])}]},
n("Her name is Vera Orlova. She taught music at the school that used to be upstairs. The boy is Misha. He isn't hers. She found him under a staircase in September, and neither of them has mentioned it since."),
{look:[
 {x:.45,y:.47,l:'Piano',set:{piano:1,vera:1},d:["Eleven keys still work. Misha plays them in order, very softly, whenever the shelling starts.","\u201cSo that something down here is on purpose,\u201d Vera says."]},
 {x:.73,y:.68,l:'Stove',d:["Burning the legs of school desks. There are names carved in them."]},
 {x:.32,y:.8,l:'A paper by the candle',d:["A child's drawing: a house, a sun, and a great many small crosses in the sky. The house has no door. He's being careful."]},
 {x:.42,y:.6,l:'Misha',set:{misha:1},d:["He's looking at my watch. I let him hold it. He puts it to his ear and frowns.","\u201cIt doesn't tick,\u201d he says. \u201cIs it dead?\u201d","\u201cIt's waiting,\u201d I tell him."]}
],need:2,prompt:'Wait for the shelling to stop'},
s('emil',"Do you love him? Stalin?"),
n("I translate, badly. Vera laughs, which I've never heard anyone do with no part of the face."),
s('vera',"They took my father in thirty-seven. For a joke. A small one."),
s('vera',"I'm not here for Stalin. I'm here because this is my street."),
{watch:'vera',intro:"One question about Vera Orlova. True, and final.",
 a:"ORLOVA, VERA. Teacher of music. Listed among the living, Stalingrad district, March 1943."},
{c:[
 {t:'Leave them the bread and your gloves.',set:{vera:1,bread:1,misha:1},r:F([n("Emil watches me do it. Then he puts his chocolate on the piano, squarely in the middle, like a man paying a bill.")])},
 {t:'Take nothing, leave nothing, and forget the door.',r:F([n("It's the safest thing. I tell myself that all the way to the bunker.")])}]}
]);

S.ch4=F([
{ch:4,title:'The Map',sub:'Sixth Army sector, 18 November 1942'},
{bg:'bunker',mus:'dread',cam:'in'},
n("Two metres of map on a kitchen table. Everyone stands around the city and stares into it like a well."),
s('veith',"I came myself. That's how worried I am, and you're not to repeat it."),
s('veith',"The army says three more days. It has said three more days for sixty days. You've had a month. How does it end?"),
n("They have all been looking at the middle. I pick up the chalk."),
{game:'map'},
n("There it is. Two thin lines of frozen men on open steppe, with nothing behind them. Everything the army eats, burns and fires comes over one bridge."),
n("At dawn a million soldiers will come out of the fog and close on that bridge like a pair of hands."),
n("And I can see the answer as clearly as I once saw where to send the boats. Move the armour tonight. Mine the crossings. Let them come, and shut the door behind them."),
n("The Soviet Union would not lose a battle. It would lose the war."),
s('veith',"You've stopped humming."),
{fx:'heart'},
n("The watch is hot. It isn't offering a fact this time. It's offering what I built it for."),
s('sys',"> WHAT IF"),
n("CHRONOS doesn't show you a picture. It makes you live there."),
{c:[{t:'Ask it. "What if I tell them?"',set:{whatif:1},r:[]}]},{spend:1},
{fx:'whiteout'}
]);

S.ch5=F([
{ch:5,title:'The Winter We Won',sub:'What if'},
{bg:'volga',mus:'victory',cam:'in'},
s('junaid',"They'll come from the north, here, and from the south, here. The nineteenth, at dawn. Move everything you have. Tonight."),
n("He moves everything he has."),
n("At dawn on the nineteenth the fog lifts and the guns are already waiting. I hear it from forty kilometres away. It doesn't sound like a battle. It sounds like a train that never finishes passing."),
{game:'strike'},
n("By December there is no Don Front. By January there is no army between us and the oil. The city falls on a Sunday. The river burns for three days, because the river is full of fuel."),
s('emil',"They say you did this. The whole army's talking about it. A little man with a piece of chalk."),
{c:[
 {t:'"I moved some arrows."',r:F([s('emil',"That's what he said you'd say. Dr Veith. He was so proud.")])},
 {t:'"How many, Emil?"',set:{asked:1},r:F([s('emil',"How many what?"),n("Then he understands. He looks at the water, and doesn't answer.")])}]},
n("Leningrad in March. Moscow in May. The Soviet Union ends on a Tuesday, in a railway car, with a borrowed pen."),
n("They give me a room with a carpet, and people stand up when I come in. For the first time in my life everyone uses my first name. They say it warmly."),
n("I had been right, completely, to three decimal places."),
{bg:'archive',mus:'archive',cam:'in'},
{card:'Four months later'},
s('veith',"You asked what happens next. Nobody asks that. Come, I'll show you. It's your work as much as anyone's."),
{look:[
 {x:.085,y:.5,l:'The drawers',d:["One drawer for each district. Every river I crossed. They go back further than the lights do."]},
 {x:.75,y:.86,l:'The card box',d:["A punched card for each household. Column nine is a single hole: FEED, or DO NOT FEED."]},
 {x:.53,y:.9,l:'The plan',d:["The plan was typed in 1941, before the first shot. It needed only one thing: that we should win.","It has a number in it. Thirty million."]},
 {x:.4,y:.95,l:'A list on top',set:{list:1},d:["Stalingrad district. Alphabetical.","ORLOVA, VERA. Music teacher. Column nine.","Under her name, in another hand: one child, not hers."]}
],need:3,prompt:'Look at what you won'},
s('veith',"The layout is yours, you know. From that report on supplies. So clear. We use it for everything."),
{c:[
 {t:'"I didn\'t know."',r:F([s('veith',"Of course you did. You've been drawing chimneys since September.")])},
 {t:'"Take her name off."',set:{vera:1},r:F([s('veith',"Whose? Oh. My dear Adolf. It isn't a list of names. It's a list of everyone.")])},
 {t:'Tear up the card.',set:{tore:1},r:F([n("It makes a very small sound. Veith waits until I've finished. Then he opens a drawer and shows me the duplicate. He isn't angry. He's sorry I had to be shown.")])}]},
{fx:'dim'},
{bg:'dhaka_dark',mus:'void',cam:'drift'},
{card:'Dhaka, 2047'},
n("The machine lets me see the end of the sentence."),
n("No lights. No traffic. No Hatirjheel. The war that ended in 1945 didn't. The country that was born in 1971 wasn't."),
n("There's a desk, and there's a recorder. I press play."),
{rec:'silence'},
n("Nothing. No old man coughing. No joke about my name. There was never a boy in Barisal who lived long enough to be anyone's grandfather."),
s('sys',"> END OF BRANCH. RETURN?"),
n("I have been asking the wrong thing for three years. I kept asking whether I was right."),
{c:[{t:'Return.',r:[]}]},
{fx:'whiteout'}
]);

S.ch6=F([
{ch:6,title:'The Night Before',sub:'18 November 1942, 23:10'},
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
{bg:'volga',mus:'void',cam:'drift'},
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
{ch:7,title:'The Cauldron',sub:'January 1943'},
{bg:'ruins_snow',mus:'winter',cam:'in'},
n("On the nineteenth, the guns. On the twenty-third, the hands closed. A quarter of a million men inside, and the snow falling on all of them equally."),
n("Thirty degrees below. The bread is two slices, then one, then a rumour."),
{if:'demoted',else:n("Veith flew out on the second of December. He shook my hand first. He said the next plane would have a seat for me. He may even have believed it.")},
n("I didn't kill these men. I keep the sentence ready. I say it to each one I step over."),
s('emil',"Professor. The wireless is still working. I thought you'd want to know that something is."),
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
{bg:'dugout',mus:'radio',cam:'in'},
{card:'30 January 1943'},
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
 junaid:{name:'Junaid',img:'junaid'},veith:{name:'Dr Konrad Veith',img:'veith'},emil:{name:'Emil Brandt',img:'emil'},vera:{name:'Vera Orlova',img:'vera'},tahmina:{name:'Tahmina',img:'tahmina'},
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
