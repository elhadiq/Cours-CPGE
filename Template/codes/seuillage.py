def seuillage(image,S=0.5):
    for i in range(len(image)):
        for j in range(len(image[i])):
            image[i,j]=0 if image[i,j]<S else 1
    return image