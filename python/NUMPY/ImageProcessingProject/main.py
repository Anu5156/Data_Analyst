#1.in vs terminal: pip install numpy matplotlib pillow
#2.pip list ,(verify there should be numpy,matplotlib,pillow)

from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

img=Image.open("images/sample.jpg")
img_array=np.array(img)
print(img_array.shape)
plt.imshow(img_array)
plt.show()
#Desktop\Data Analyst\python\NUMPY\ImageProcessingProject> python main.py 
#(1600, 1220, 3) --->(Height,width,3)

#Convert the image into Grayscale

gray=np.mean(img_array,axis=2)
plt.imshow(gray,cmap="gray")
plt.show()


