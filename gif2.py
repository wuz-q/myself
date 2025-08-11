import imageio.v2

img_paths =['img/聪明人/1.jpg','img/聪明人/2.jpg','img/聪明人/3.jpg',
             'img/聪明人/4.jpg'] 
gif_images = []
for path in img_paths:
    gif_images.append(imageio.v2.imread(path))
imageio.mimsave("img/聪明人.gif",gif_images,duration=1)
