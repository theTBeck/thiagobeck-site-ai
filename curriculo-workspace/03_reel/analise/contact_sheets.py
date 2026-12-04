from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json
root=Path(__file__).parent
samples=json.loads((root/'samples.json').read_text())
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',20)
for name,times in samples.items():
    sheet=Image.new('RGB',(1536,990),'#151515')
    draw=ImageDraw.Draw(sheet)
    for i,t in enumerate(times):
        im=Image.open(root/'frames'/f'{name}_{t}.jpg')
        im.thumbnail((500,282))
        x=(i%3)*512+6;y=(i//3)*330+32
        sheet.paste(im,(x+(500-im.width)//2,y))
        draw.text((x,y-27),f'{name} | {t}s',font=font,fill='white')
    sheet.save(root/(name+'-sheet.jpg'),quality=90)
