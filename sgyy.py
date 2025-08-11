import jieba
txt = open ('三国演义.txt','r',encoding='utf-8').read()
words =jieba.lcut(txt)
'''
excludes={'将军', '却说', '二人', '不可', '荆州', '不能','如此', '商议', '如何',
         '主公', '军士', '左右','引兵','次日', '军马', '赵云', '大喜', '孙权', 
         '天下', '东吴', '于是', '今日','不敢', '魏兵', '陛下', '一人', '都督', 
         '人马', '不知','汉中', '只见', '众将','后主','先主'}
'''
counts ={}
for word in words:
    if len(word)==1:
        continue
    elif word == "诸葛亮" or word == "孔明曰":
        rword = "孔明"
    elif word == "关公" or word == "云长":
        rword = "关羽"
    elif word == "玄德" or word == "玄德曰":
        rword = "刘备"
    elif word == "孟德" or word == "丞相":
        rword = "曹操"
    else:
        rword = word
    counts[rword]=counts.get(rword,0)+1
'''    
for word in excludes:
    del counts[word]
'''
items =list(counts.items())
items.sort(key=lambda x:x[1],reverse=True)
for i  in range(10):
    word,count=items[i]
    print('{0:<10}\t{1:>5}'.format(word,count))
#词云分析
import wordcloud
import matplotlib.pyplot as plt
import numpy                        # numpy数据处理库
from PIL import Image               # 图像处理库
mask = numpy.array(Image.open( 'beijing.jpg'))     # 定义词频背景
# 设置词云相关参数
wc = wordcloud.WordCloud(
 font_path = 'C:\Windows\Fonts\msyh.ttc', # 设置字体（这里选择“仿宋”）
 background_color='white',                   # 背景颜色
 mask = mask,                                # 文字颜色+形状（有mask参数再设定宽高是无效的）
                    
 max_font_size = 150 ,                        # 最大字号
 stopwords={'曰'},  # 设置停用词，不再词云图中表示
)
wc.generate_from_frequencies(counts)
wc.recolor(color_func=wordcloud.ImageColorGenerator(mask))
plt.imshow(wc)
plt.axis("off")
plt.show()
wc.to_file( '词云.jpg')
