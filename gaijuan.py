import xlrd
import os

workbook = xlrd.open_workbook(filename=r'素材文件夹1\answer.xls')
table = workbook.sheets()[0]
answer_list = []
for i in range(1,11):
    answer_list.append(table.cell_value(8,i))
print(answer_list)

for file in os.listdir("素材文件夹2"):
    workbook = xlrd.open_workbook(os.path.join('素材文件夹2',file))
    table = workbook.sheets()[0]

    stu_list = []
    for i in range(1,11):
        stu_list.append(table.cell_value(8,i))
    print(stu_list)

    score = 0
    for i in range(10):
        if answer_list[i] == stu_list[i]:
            score += 2
    print(score)

    oldname = os.path.join("素材文件夹2",file)
    newname = os.path.join(oldname +"({}分).xls".format(score))
    print(newname)
 
    os.rename(oldname,newname)
