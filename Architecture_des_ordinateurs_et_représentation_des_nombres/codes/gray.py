def Monochrome(image):
    return 0.2126*image[:,:,0]+0.7152 *image[:,:,1]+0.0722 *image[:,:,2]
def triplet(image):
    return np.array([[[c]*3 for c in l]for l in image])