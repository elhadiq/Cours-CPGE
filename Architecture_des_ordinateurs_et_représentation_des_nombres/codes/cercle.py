def norm2(i,j):
    return np.sqrt(i**2+j**2)
def cercle(image,ep=1):
    mx,my=len(image)//2,len(image[0])//2
    rayon=min(mx,my)
    epaiseur=ep*rayon
    blue=np.array([0,0,1])
    masque=[[norm2(i-mx,j-my)<rayon and norm2(i-mx,j-my)>rayon-epaiseur for j in range(len(image[0]))]for i in range(len(image))]
    image[masque]=blue
