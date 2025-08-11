import xlwt


# 创建excel文件
filename=xlwt.Workbook()

# 添加工作表，命名为“test”
sheet=filename.add_sheet("test")



# 写入内容，第4行第3列写入‘王菲’

hello=u'王菲'

sheet.write(3,2,hello)



# 指定存储路径，如果当前路径存在同名文件，会覆盖掉同名文件
filename.save("test1.xls")
