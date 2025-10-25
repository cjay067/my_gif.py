import imageio.v3 as iio

filenames = ['gta-pic1.jpg', 'gta-pic3.jpg']
images = []

for filename in filenames:
    images.append(iio.imread(filename))
    
iio.imwrite('gta.gif', images, duration = 500, loop = 0)