import barcode
from barcode.writer import ImageWriter
import random
import os
import win32print
from PIL import Image
import math
import sys
#import win32api

class CustomWriter(ImageWriter):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        font_path=""
        if sys.platform=="win32":
            font_path="C:\\Windows\\Fonts\\arial.ttf"
        else:
            font_path = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
        self.font_path=font_path

def generate():
    code_list=[]
    image_list=[]
    # 1. 选择条形码类型和指定使用ImageWriter来生成图片
    # 可选格式：'code128', 'ean13', 'ean8', 'upc', 'isbn10', 'isbn13', 'code39' 等
    barcode_class = barcode.get_barcode_class('code128')
    file=open("generated.txt","r")
    generated_list=file.readlines()
    file.close()
    # 2. 创建条形码对象，传入你想要编码的数据
    # 注意：数据必须符合所选条形码格式的要求（例如，EAN-13必须是12或13位数字）
    file=open("generated.txt","a")
    while len(code_list)<50:
        code=random.randint(100000000000,999999999999)
        if code not in code_list and code not in generated_list:
            code_list.append(code)
            file.write(str(code)+"\n")
            my_barcode = barcode_class(str(code), writer=CustomWriter())
            filename = my_barcode.save(str(code))
        else:
            continue
    file.close()
    collage = Image.new('RGB', (1882, 3100), (255,255,255))
    for i in code_list:
        image=Image.open(str(i)+".png")
        image=image.resize((math.floor(image.size[0]*1.3),math.floor(image.size[1]*1.3)),Image.LANCZOS)
        image_list.append(image)
    img_width,img_height=image_list[0].size
    img_width+=10
    img_height+=10
    number1=6
    number2=4
    index=0
    for i in range(number1):
        for j in range(number2):
            y=i*(img_height+30)
            x=j*(img_width+80)
            collage.paste(image_list[index],(x,y))
            index+=1
    index=0
    collage.save("result.jpg")
    for i in image_list:
        i.close()
    for i in code_list:
        os.remove(str(i)+".png")
    try:
        default_printer=win32print.GetDefaultPrinter()
    except:
        return False
    #打印
    os.system('mspaint /pt result.jpg "'+default_printer+'"')
    os.system('mspaint /pt result.jpg "'+default_printer+'"')
    return True