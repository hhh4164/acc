from PIL import Image, ImageDraw, ImageFont
import pandas as pd
import os

def run():
# csv -> txt
    if not os.path.exists('resources/output.txt'):
        df = pd.read_csv('resources/char.csv', encoding='utf-8', header=None, nrows=500, usecols=range(10))

        with open('resources/output.txt', mode='w', encoding='utf-8') as output:
            for col in df.columns:
                for value in df[col]:
                    output.write(f"{value.replace(' ', '')}")

# txt -> png
    if not os.path.exists('charImg'):

        font = ImageFont.truetype('resources/NotoSansMonoCJKsc-VF.ttf', size=125)
        path = 'charImg'
        os.makedirs(path, exist_ok=True)

        file=open('resources/output.txt', 'r', encoding='utf-8')
        i = 0
        while 1:
            char = file.read(1)
            if not char:
                break
            img = Image.new("RGB", (250,250), (255,255,255))
            draw = ImageDraw.Draw(img)
            draw.text((58,50),char, font=font, fill=(0,0,0))
            img.save(f"charImg/{i}.png")
            i+=1



