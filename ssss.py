import jieba
import wordcloud

import matplotlib.pyplot as plt
import numpy                       
from PIL import Image              

txt = open ('三生三世枕上书.txt','r',encoding='utf-8').read()
words =jieba.lcut(txt)
counts ={}
for word in words:
    if len(word)==1:
        continue   
    else:
        rword = word
    counts[rword]=counts.get(rword,0)+1

items =list(counts.items())
items.sort(key=lambda x:x[1],reverse=True)

with open("top_20_characters.txt", "w", encoding="utf-8") as file:
    for i  in range(20):
        word,count=items[i]
        print('{0:<10}\t{1:>5}'.format(word,count),file=file)
           
mask = numpy.array(Image.open( 'bj.jpg'))

wc = wordcloud.WordCloud(
 font_path = 'C:\Windows\Fonts\msyh.ttc',   
 background_color='white',                   
 mask = mask,
 max_font_size = 150 ,
 stopwords={'这个'}
)
wc.generate_from_frequencies(counts)
wc.recolor(color_func=wordcloud.ImageColorGenerator(mask))
plt.imshow(wc)
plt.axis("off")
plt.show()
wc.to_file( '词云1.jpg')

