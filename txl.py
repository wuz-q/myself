print('''|---欢迎进入通讯录程序---|

|---1、 查询联系人资料-------|
|---2、 插入新的联系人-------|
|---3、 删除已有联系人-------|
|---4、 显示所有联系人资料---|
|---5、 退出通讯录程序-------|''')

addressBook={'aa':123,'bb':124}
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
    
        print("以上是通讯录里的{}位成员".format(i))

        continue
    if item==5:
        print("|---感谢使用通讯录程序---|")
        break
    
    if item==1:
        print("你选择了{}".format(item))
        name=input('请输入联系人名字：')
        try:
            print("该联系人的电话是: ",addressBook[name])
        except:
            print("该联系人不存在")

    if item==2:
        print("你选择了{}".format(item))
        newname=input('请输入新的联系人名字：')
        newphone=input('请输入新的联系人电话：')
        
        addressBook[newname]=newphone
        print ("新的联系人：",newname)
        print ("联系方式是：",newphone)
        
    if item==3:
        print("你选择了{}".format(item))
        deletename=input('请输入要删除的联系人名字：')
        
        
        try:
            del addressBook[deletename]
            print("该联系人{}已删除".format(deletename))
        except:
            print("该联系人不存在，无法删除")
        


