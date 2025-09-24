def miroir(image):
    return [[l[i] for i in range(len(l)-1,-1,-1)] for l in image]