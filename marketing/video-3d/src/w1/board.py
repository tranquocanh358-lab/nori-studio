from PIL import Image
from pathlib import Path
import sys
p=Path(sys.argv[1])
board=Image.new('RGB',(1440,640))
for i,n in enumerate([42,176,252,431]):
    with Image.open(p/'Storyboard'/f'{n:04d}.jpg') as frame:
        board.paste(frame.resize((360,640),Image.Resampling.LANCZOS),(i*360,0))
board.save(p/'Storyboard.jpg',quality=95)
