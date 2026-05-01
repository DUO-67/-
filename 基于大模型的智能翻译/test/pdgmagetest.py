import  pandas as pd
import pdfplumber
from pdfminer.pdftypes import PDFStream

# 加载一个pdf文件
pdf = pdfplumber.open('./test.pdf')
page1 = pdf.pages[0]
page2 = pdf.pages[1]

print(page1.images)
print(page2.images)

#直接提取某一页中的照片
img = page2.images[0]
ppoint = (img['x0'],img['top'],img['x1'],img['bottom'])
page2.crop(ppoint).to_image(antialias=True,resolution=1080).save('test2.png')
