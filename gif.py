from PIL import Image
im = Image.open('img\\ggg.gif')
i=1
print('start')
im.save('img\\ggg\\ggg{:02d}.png'.format(im.tell()))
print(i)

try:
    while True:
        im.seek(im.tell()+1)
        im.save(r'img\ggg\ggg{:02d}.png'.format(im.tell()))
        i=i+1
        print(i)
except:
    print("处理结束!")
