# The Seventh Voice: Stalingrad

[![Title screen: two figures in a ruined, snowbound street](docs/title.jpg)](https://junaid-ahmed-rupok.github.io/the-seventh-voice/)

A first-person war game with a story, played in the browser. Adolf Junaid, a mathematician from Dhaka in 2047, falls into 1942 knowing the one move that would break the Soviet Union. He is taken to Hitler, disbelieved, handed a rifle and sent to the front. Survive the battles. Then decide what to do with what you know.

**Play it:** https://junaid-ahmed-rupok.github.io/the-seventh-voice/

About 45 minutes, four battles, three endings. Best on a laptop with a mouse and headphones; touch controls work on phones held sideways. Bloody, and meant for adults.

## Screenshots

| | |
| --- | --- |
| ![Burning tanks and bodies on the steppe at dusk](docs/ridge.jpg)<br>**The Ridge.** After the attack. | ![Firing a machine gun across the wire](docs/mg.jpg)<br>**The machine gun.** Short bursts, or the barrel overheats. |
| ![A shell explodes in a ruined street](docs/street.jpg)<br>**The Street.** House to house in Stalingrad. | ![A Panzer IV in the snow, engaging enemy tanks](docs/tank.jpg)<br>**The Winter We Won.** Command a tank. |
| ![Soldiers advancing over snow under a flare](docs/cauldron.jpg)<br>**The Cauldron.** The last stand. | ![A man seen from behind at a window, officers around a map table](docs/forest.jpg)<br>**The Forest.** The meeting. |
| ![Vera Orlova in a candlelit cellar](docs/cellar.jpg)<br>**The cellar.** Vera, a piano and eleven working keys. | ![Junaid beside a lamplit war map](docs/bunker.jpg)<br>**The map.** The night he has to choose. |

## Controls

| In battle | Keys |
| --- | --- |
| Move, run, crouch | W A S D, Shift, C |
| Fire, aim | Left mouse, right mouse |
| Reload, grenade, change gun | R, G, Q |
| Man a gun, take ammunition | E |
| Tank | W S drive, A D turn, left mouse cannon, Space machine gun, right mouse sight |
| Menu | Esc |

In the story, click or press Space to go on, and use the number keys to choose.

Battles save at checkpoints and the story saves at each chapter. If a battle is too hard, turn on easier fighting or skip it from the menu. Settings also include larger text and a calm camera with no shaking or flashes.

## Run it on your computer

```
git clone https://github.com/Junaid-Ahmed-Rupok/the-seventh-voice
cd the-seventh-voice
python -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` directly won't work, because browsers block image loading into WebGL from local files.

## How it is made

- Every location and character is a 3D model, path-traced in Blender Cycles by the scripts in `render/`.
- `js/view.js` gives each picture depth, camera movement, snow, rain, smoke, fire and water in real time.
- `js/sound.js` creates all music and sound in the browser. There are no audio files.
- `js/story.js` holds the whole script. Edit the text there to change the story.
- `js/war*.js` is the combat engine: soldiers, tanks, guns, explosions and the four battles, drawn live with three.js.
- `js/play.js` holds the smaller hands-on scenes.

No build step, no server and no paid service.

## History

The Soviet Union won at Stalingrad. In this game, the winter in which it loses is a "what if", and it is shown as a catastrophe. All characters except Hitler are invented, and so is his conversation with Junaid. He is only ever seen from behind. The game contains no Nazi symbols.

## Credits

- Story concept: Junaid Ahmed Rupok
- [three.js](https://threejs.org) and [three-mesh-bvh](https://github.com/gkjohnson/three-mesh-bvh) (MIT)
- Human base mesh: [MakeHuman / MPFB](https://github.com/makehumancommunity) (CC0)
- Chronograph Watch, from [Khronos glTF Sample Assets](https://github.com/KhronosGroup/glTF-Sample-Assets) (CC BY 4.0), lighting and scale changed
- Diffuse Transmission Teacup, from the same collection (CC0)
- Fonts: Vollkorn, Tiro Bangla, Courier Prime (SIL Open Font License)
