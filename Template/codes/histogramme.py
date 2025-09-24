def histogram(image_grise):
    histo=dict()
    for l in image_grise:
        for c in l:
            if c not in histo:
                histo[c]=1
            else:
                 histo[c]+=1
    return histo.items()