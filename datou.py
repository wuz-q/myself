from PIL import Image
newIm = Image.new('RGB',(1200,1200),'red')

im =Image.open(r'kfc.jpg')

print(im.size)
w,h = im.size

nw =int(300)
nh =int(nw * h/w)
im.thumbnail((nw,nh))

for i in range(0,1200,nw):
        for j in range(0,1200,nh):
            newIm.paste(im,(i,j))

newIm.save(r'kfc1.jpg')
