import jieba
import wordcloud

import matplotlib.pyplot as plt
import numpy                       
from PIL import Image              

txt = open ('三国演义.txt','r',encoding='utf-8').read()
words =jieba.lcut(txt)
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

items =list(counts.items())
items.sort(key=lambda x:x[1],reverse=True)
for i  in range(20):
    word,counts=items[i]
    print('{0:<10}\t{1:>5}'.format(word,counts))

'''
mask = numpy.array(Image.open( '背景.jpg'))

wc = wordcloud.WordCloud(
 font_path = 'C:\Windows\Fonts\msyh.ttc',   
 background_color='white',                   
 mask = mask,
 max_font_size = 150 ,                       
 stopwords={'曰'}, 
)
wc.generate_from_frequencies(counts)
wc.recolor(color_func=wordcloud.ImageColorGenerator(mask))
plt.imshow(wc)
plt.axis("off")
plt.show()
wc.to_file( '词云.jpg')
'''
