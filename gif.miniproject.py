# -*- coding: utf-8 -*-
"""
Created on Wed Dec 24 05:53:46 2025

@author: aliza
"""

import imageio.v3 as iio

filenames= ['smile1.png', 'smile2.png']
images= []

for filename in filenames:
    images.append(iio.imread(filename))
    
iio.imwrite('smile.gif', images, duration=500, loop=0)



    