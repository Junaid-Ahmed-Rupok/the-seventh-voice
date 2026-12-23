cd /home/claude/work/sets/out; O=/home/claude/the-seventh-voice/assets/sets
for n in "$@"; do cp $n.json $O/; python3 -c "
from PIL import Image; import sys; im=Image.open('$n.png'); im.save('$O/$n.webp',quality=86,method=4)"; (cd ../../cast; node opt.mjs ../sets/out/$n.glb $O/$n.glb | tail -1); ls -la $O/$n.webp | awk '{print $5}'; done
