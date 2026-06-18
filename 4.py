from PIL import Image 
# Open an image 
img = Image.open('IMG_1767.JPG') 
print('Image format :', img.format) 
print('Image size   :', img.size) 
print('Image mode   :', img.mode) 
# Convert to grayscale and save 
gray_img = img.convert('L') 
gray_img.save('gray_output.jpg') 
print('Grayscale image saved as gray_output.jpg')