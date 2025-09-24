def AjouteCadre(image):
    n=len(image)
    e=int(0.1*n)
    blue=np.array([0,0,1])
    image[0:e,:]=blue
    image[-e:-1:]=blue
    image[:,0:e]=blue
    image[:,-e:-1]=blue

