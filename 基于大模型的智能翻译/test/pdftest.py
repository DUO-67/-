import pdfplumber
#打开一个pdf文件
pdf = pdfplumber.open('./test.pdf')
#得到pdf的源数据和页数
print(pdf.metadata)
print(pdf.pages)

page1 = pdf.pages[0]
page2 = pdf.pages[1]
#打印出page对象的各种属性
# print(page1.width)
# print(page1.height)

#提取内容
# #1、提取文本内容
# print(page1.extract_text())
# #2、提取图片
# print(page2.images)
# #3、提取表格
print(page1.extract_tables())
