import xlwt
filename=xlwt.Workbook()
sheet=filename.add_sheet("t")

print('''|---欢迎进入宿舍管理系统---|

|---1、 查询学生入住信息-------|
|---2、 插入新的学生-------|
|---3、 删除已有学生-------|
|---4、 显示所学生入住信息有---|
|---5、 退出宿舍管理系统-------|''')

addressBook={'张三':233,'李四':605}
sheet.write(3,2,addressBook)
while True:
    temp=input('\n请输入指令代码：')
    if not temp.isdigit():
        print("输入的指令错误，请按照提示输入")
        continue
    item=int(temp)
    if item==4: 
        print("你选择了{}".format(item))
        
        dict1List=addressBook.keys()
        i=0
        for member in dict1List:
            print(member,':',addressBook[member])
            i=i+1
    
        print("以上是学生入住信息的{}位成员".format(i))

        continue
    if item==5:
        print("|---感谢宿舍管理系统使用---|")
        break
    
    if item==1:
        print("你选择了{}".format(item))
        name=input('请输入学生名字：')
        try:
            print("该学生宿舍是: ",addressBook[name])
        except:
            print("该学生不存在")

    if item==2:
        print("你选择了{}".format(item))
        newname=input('请输入新的学生名字：')
        newhome=input('请输入新的学生宿舍：')
        
        addressBook[newname]=newhome
        print ("新的学生：",newname)
        print ("宿舍号是：",newhome)
        sheet.write(3,2,newname)
        
    if item==3:
        print("你选择了{}".format(item))
        deletename=input('请输入要删除的学生名字：')
        
        
        try:
            del addressBook[deletename]
            print("该学生{}已删除".format(deletename))
        except:
            print("该学生不存在，无法删除")
        
filename.save("t1.xls")


