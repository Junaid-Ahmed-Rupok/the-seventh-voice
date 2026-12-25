# The Seventh Voice: Stalingrad

[![Title screen: two figures in a ruined, snowbound street](docs/title.jpg)](https://junaid-ahmed-rupok.github.io/the-seventh-voice/)

A war game with a story, played in the browser: on foot, in a tank and in the air. In 1943 a voice on the radio from Stalingrad saved a starving boy in Bengal, and gave its name: Adolf Junaid. In 2047 the boy's grandson carries that name. He and Shama Braun build a machine to look into the past, and it takes them there.

They want different things. Shama's great-grandfather Karl was shot down over Stalingrad and never found: she means to find him alive and get him out. Junaid means to help Germany beat the Soviet Union, because he has worked out that it would break the British Empire and stop the famine that starved Bengal in 1943. He knows the one move that would do it. The game lets him make it, and shows him what he has won. Survive the battles. Decide what to do with what you know. Then bring Karl out of the city and fly home to 2047.

**Play it:** https://junaid-ahmed-rupok.github.io/the-seventh-voice/

About an hour and a half, eleven battles, a free flight mode, three endings. Best on a laptop with a mouse and headphones; touch controls work on phones held sideways. Bloody, and meant for adults.

## Screenshots

Everything below is drawn live in the browser.

| | |
| --- | --- |
| ![A man seen from behind in front of a wall map, his shadow across the Eastern Front](docs/shadow.jpg)<br>**The Forest.** The meeting. | ![Officers around a map table, a man at the window](docs/forest.jpg)<br>**The map room.** |
| ![Emil on a battlefield at dusk](docs/ridge.jpg)<br>**The Ridge.** After the attack. | ![Vera Orlova by candlelight in a cellar](docs/cellar.jpg)<br>**The cellar.** Vera and Misha. |
| ![Soldiers on wooden benches in a moving railway carriage](docs/train.jpg)<br>**The train.** Walk through it to the gun wagon. | ![A column of prisoners walking through snow](docs/steppe.jpg)<br>**The end.** February 1943. |
| ![Firing a machine gun at an attack](docs/mg.jpg)<br>**The machine gun.** | ![Street fighting in a ruined city](docs/street.jpg)<br>**The Street.** |
| ![A fighter chasing an enemy over the Volga](docs/eagles.jpg)<br>**The Eagles.** Fly the fighter. | ![A dive bomber diving on a tank column](docs/stuka.jpg)<br>**The Dive.** Fly the Stuka. |
| ![Flamethrower in thick jungle](docs/jungle.jpg)<br>**The Green Hell.** Barishal, the deadliest battle in the game. | ![Shama Braun in front of her fighter](docs/airfield.jpg)<br>**The airfield.** Shama Braun. |
| ![Choosing a Heinkel bomber in the hangar](docs/hangar.jpg)<br>**Choose your aircraft.** | ![Adolf Junaid on the airfield at dusk](docs/junaid.jpg)<br>**Adolf Junaid.** |
| ![Tanks race the train at dusk](docs/chase.jpg)<br>**The chase.** Fight from the gun wagon. | ![A snowbound street under fire](docs/rescue.jpg)<br>**The Last Street.** Get Karl Braun out. |
| ![Adolf Junaid in six outfits](docs/wardrobe.jpg)<br>**Dressed for the mission.** Home, flying, the front, winter, jungle, and one suit. | ![A bunker lamp over Dr Veith](docs/bunker.jpg)<br>**Dr Veith.** |
| ![A Panzer IV in the snow](docs/tank.jpg)<br>**The Winter We Won.** Command a tank. | ![Dr Veith under a bunker lamp](docs/bunker.jpg)<br>**The bunker.** Dr Veith. |

## Controls

| In battle | Keys |
| --- | --- |
| Move, run, crouch | W A S D, Shift, C |
| Fire, aim | Left mouse, right mouse |
| Reload, grenade, change gun | R, G, 1 to 5 or Q (3 anti-tank rifle, 4 flamethrower, 5 machine gun) |
| Call dive bombers | V, when they are ready |
| Man a gun, take ammunition | E |
| Destroy a tank | 3 for the anti-tank rifle, hold right mouse to aim, left mouse to fire. Or press E at an anti-tank gun |
| Tank | W S drive, A D turn, left mouse cannon, Space machine gun, right mouse sight |
| Choose an aircraft | Before each air battle, or **Aircraft** on the title screen: Messerschmitt Bf 109, Ju 87 Stuka, Heinkel He 111, or a captured Yak-1 or Il-2 |
| Aircraft | Mouse steers, A D roll, Q E rudder, V levels out |
| Aircraft power | W S or the mouse wheel, Shift for boost, R for air brakes |
| Aircraft weapons | Left mouse guns (no reloading, no overheating), right mouse zoom or bomb sight, G bombs and rockets, C rear gun |
| Aircraft view and flying mode | F changes the view. X switches between easy flying and full control, where the mouse is the stick and you can fly loops and rolls |
| Menu | Esc |

In the story, click or press Space to go on, and use the number keys to choose. Skip, or the Tab key, jumps to the next choice or battle.

Battles save at checkpoints and the story saves at each chapter. If a battle is too hard, turn on easier fighting or skip it from the menu. Settings also include larger text and a calm camera with no shaking or flashes.

## Run it on your computer

```
git clone https://github.com/Junaid-Ahmed-Rupok/the-seventh-voice
cd the-seventh-voice
python -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` directly won't work, because browsers block image loading into WebGL from local files.

## How it is made

- **Cutscenes are real-time 3D, not video files.** `js/film.js` is the film unit: sets, actors, camera moves, focus and lip movement. `js/film-scenes.js` says who stands where.
- **Baked light.** Each room is modelled in Blender, and its light is path-traced once with Cycles and stored in a texture. Moving lamps, shadows and reflections are added live.
- **Motion capture.** People walk, talk, listen and sit with captured movement, plus blinking and mouth shapes that follow the text.
- **The lens.** `js/post.js` adds ambient occlusion, depth of field, bloom, a film tone curve, colour grading and grain.
- **Battles.** `js/war*.js` is the combat engine: soldiers, tanks, guns, explosions and seven ground battles, drawn with three.js. `js/war-chaos.js` runs the rest of the war around you: stray shells, tracers, falling walls, aircraft and men shouting. `js/war-jungle.js` grows the jungle and brings it down again: mortars, snipers in the trees, burning huts, falling trunks. `js/war-train.js` builds the moving train.
- **Aircraft.** `js/air.js` is the flying engine: flight, enemy pilots, bombs, rockets and flak. Four missions are in `js/air-missions.js`. The six aircraft are modelled and painted by the scripts in `render/air`.
- **Sound.** `js/sound.js` creates the music and story effects in the browser. In battle, the guns, shells, aircraft, tanks, train, shouts and screams are cut from real recordings, including a Karabiner 98k, a Messerschmitt Bf 109 and a soldiers' medical exercise (`assets/sfx`, built by `render/sound`, played by `js/war-sound.js`). 440 spoken lines are clips in `assets/voice`, played by `js/voice.js`, which also drives the actors' mouths. Those are computer voices, made with the scripts in `render/voice`.
- **Script.** `js/story.js` holds the whole story. Edit the text there to change it.

The tools that build the sets, people and maps are in `render/`. There is no server and no paid service. On a computer without WebGL 2, or with `?simple` added to the address, the game uses still pictures for the cutscenes.

## History

The Soviet Union won at Stalingrad. In this game, the winter in which it loses is a "what if", and it is shown as a catastrophe. All characters except Hitler are invented, and so is his conversation with Junaid. He is named on screen but only ever seen from behind. How far the war caused the Bengal famine is still argued about, and the idea that a German victory would have prevented it is Junaid's mistake, not history. The bombing of Baku, the campaign in Bengal and Shama's flight never happened. Nazi flags with the swastika hang on the wall in the two rooms where Hitler appears, as they did then. They are there to show who he was, not to honour him. The aircraft carry plain crosses.

## Credits

- Story concept: Junaid Ahmed Rupok
- [three.js](https://threejs.org) and [three-mesh-bvh](https://github.com/gkjohnson/three-mesh-bvh) (MIT)
- People and motion capture: [Microsoft Rocketbox Avatar Library](https://github.com/microsoft/Microsoft-Rocketbox) (MIT, © 2020 Microsoft), with period uniforms, helmets and webbing added
- Voices, all synthetic: [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) (Apache 2.0); Bangla by [Mimic 3](https://github.com/MycroftAI/mimic3-voices), trained on Google's open Bengali recordings. No real person's voice is imitated
- Gun recordings, including a real Mosin-Nagant and PPSh-41: The Free Firearm Sound Library by Ben Jaszczak, Brian Nelson, Kevin Heras and Matthew Nanney (CC0). Explosions, artillery, voices, aircraft, tank and train: recordings from Freesound, OpenGameArt, Wikimedia Commons and the USC Optical Sound Effects Library, nearly all CC0. The Daimler-Benz engine is by Fight2FlyPhoto (CC BY 3.0) and the re-enactment battle by Cheeseheadburger (CC BY 4.0). Full list in [assets/sfx/CREDITS.md](assets/sfx/CREDITS.md)
- Coastlines on the maps: Natural Earth (public domain), through [world-atlas](https://github.com/topojson/world-atlas)
- Human base mesh: [MakeHuman / MPFB](https://github.com/makehumancommunity) (CC0)
- Chronograph Watch, from [Khronos glTF Sample Assets](https://github.com/KhronosGroup/glTF-Sample-Assets) (CC BY 4.0), lighting and scale changed
- Diffuse Transmission Teacup, from the same collection (CC0)
- Fonts: Vollkorn, Tiro Bangla, Courier Prime (SIL Open Font License)
