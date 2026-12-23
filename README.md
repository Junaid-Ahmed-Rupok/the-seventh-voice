# The Seventh Voice: Stalingrad

A cinematic story game that runs in the browser. Adolf Junaid, a mathematician from Dhaka in 2047, falls into 1942 knowing the one move that would break the Soviet Union. You play the winter he makes it. Then you play the night he has to choose again.

**Play it:** https://junaid-ahmed-rupok.github.io/the-seventh-voice/

About 30 minutes, three endings. Best on a laptop with headphones; it also works on phones.

## Controls

| Action | Mouse or touch | Keyboard |
| --- | --- | --- |
| Continue | Click anywhere | Space or Enter |
| Choose | Click a line | Number keys |
| Run | Hold the button | Hold Space |
| Menu, saves, settings | Menu button | Esc |

Progress saves at each chapter. Settings include easier action scenes, larger text, and a calm camera with no shaking or flashes.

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
- `js/play.js` holds the four hands-on scenes.

No build step, no server and no paid service.

## History

The Soviet Union won at Stalingrad. In this game, the winter in which it loses is a "what if", and it is shown as a catastrophe. All characters are invented. The game contains no Nazi symbols and does not depict real leaders.

## Credits

- Story concept: Junaid Ahmed Rupok
- Human base mesh: [MakeHuman / MPFB](https://github.com/makehumancommunity) (CC0)
- Chronograph Watch, from [Khronos glTF Sample Assets](https://github.com/KhronosGroup/glTF-Sample-Assets) (CC BY 4.0), lighting and scale changed
- Diffuse Transmission Teacup, from the same collection (CC0)
- Fonts: Vollkorn, Tiro Bangla, Courier Prime (SIL Open Font License)
