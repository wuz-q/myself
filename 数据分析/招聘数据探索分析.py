import pandas as pd
import re
job_info = pd.read_csv('job_info.csv', encoding='GBK', header=None)
job_info.head()

job_info.columns =['公司', '岗位', '工作地点', '工资', '发布日期']
job_info.head()

print(job_info['岗位'].value_counts().index[0])

print(job_info[job_info['发布日期'] == '09-03'])

job_info.loc[(job_info['工作地点'].apply(lambda x: '深圳' in x)) & (job_info['岗位'] =='数据分析师'), :]

job_info['工资'].str[-1].value_counts()
job_info['工资'].str[-3].value_counts()
index1 = job_info['工资'].str[-1].apply(lambda x: x in ['月', '年'])
index2 = job_info['工资'].str[-3].apply(lambda x: x in ['千', '万'])
job_info_new = job_info[index1 & index2]
job_info_new.shape

def get_max_min_value(x):
    try:
        if x[-3] == '万':
            a = [float(i) * 10000 for i in re.findall('\d+\.?\d*', x)]
        elif x[-3] == '千':
            a = [float(i) * 1000 for i in re.findall('\d+\.?\d*', x)]
        if x[-1] == '年':
            a = [i/12 for i in a]
    except:
        pass
    return a
salary = job_info_new['工资'].apply(get_max_min_value)
job_info_new['最低工资'] = salary.str[0]
job_info_new['最高工资'] = salary.str[1]