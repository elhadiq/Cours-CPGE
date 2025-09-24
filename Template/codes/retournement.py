def retournemet(image):
    n,_,_=image.shape
    for i in range(n//2):
        image[i],image[n-1-i]=copy(image[n-1-i]),copy(image[i])
        #essayer d'enlever copy