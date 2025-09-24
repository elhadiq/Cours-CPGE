image_grise2=Monochrome(img)
histo2=sorted(histogram(image_grise2))
pixels,occurences=np.array(histo2).transpose()
plt.plot(pixels,occurences)