#!/bin/bash
# proof.sh <lang> <frames> <sheet.png> [width] [samples] [columns]: sends the scene, renders small stills on the PC into a new folder, brings one sheet back
P=O:/Burrito/projects/QA-Wrap-slab; D=$(dirname "$0"); T=$(mktemp -d); R=p$(date +%H%M%S); scp -q $D/scene.py deskb:$P/
ssh deskb "O:\\Apps\\blender-5.3.1-windows-x64\\blender.exe -b --factory-startup -P $P/scene.py -- $1 $P/out/$R ${4:-800} ${5:-24} $2" 2>&1 | grep -E "RENDERED|rror|line "; scp -q deskb:$P/out/$R/*.jpg $T/
uv run -q --with pillow python -c "
import sys,glob
from PIL import Image
L=[Image.open(f) for f in sorted(glob.glob(sys.argv[1]+'/*.jpg'))];c=int(sys.argv[3]);w,h=L[0].size;s=Image.new('RGB',(w*c,h*((len(L)+c-1)//c)));[s.paste(i,(w*(k%c),h*(k//c))) for k,i in enumerate(L)];s.save(sys.argv[2])" "$(cygpath -m $T)" "$3" ${6:-2}
