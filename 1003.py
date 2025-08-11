import os
rootdir = "测试文件夹"
list1 = os.listdir(rootdir)
for i in range(len(list1)) :
    print(list1[i])

dir1 = "测试文件夹"
list1 = os.listdir(dir1)
for i in range(len(list1)) :
    if '_' in list1[i]:
        oldname = list1[i]
        oldname = os.path.join(dir1,oldname)
        pos= oldname.find('_')
        newname = oldname[pos+1:]
        newname = os.path.join(dir1,newname)
        print(oldname)
        print(newname)
        os.rename(oldname,newname)
