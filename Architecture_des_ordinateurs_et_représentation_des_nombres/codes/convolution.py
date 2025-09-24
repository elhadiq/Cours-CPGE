def convolution(image,noyeau):
    l,c=image.shape
    image_augmentee=np.zeros((l+2,c+2))
    image_augmentee[1:-1,1:-1]=image
    newimage=np.zeros_like(image)
    for i in range(l):
        for j in range(c):
            newimage[i,j]=abs(sum(sum(noyeau*image_augmentee[i:i+3,j:j+3])))
    return newimage
