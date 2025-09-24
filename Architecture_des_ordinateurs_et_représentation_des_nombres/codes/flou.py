def flou(image):
    return (image[2:,2:]+image[2:,1:-1]+image[2:,:-2]+\
    image[1:-1,2:]+image[1:-1,:-2]+\
    image[:-2,2:]+image[:-2,1:-1]+image[:-2,:-2])/9