import cv2
import numpy as np
from numpy.matlib import rand


def vypocet_podobnosti(soubor_1, soubor_2):

    #načtení obrázků
    img_1 = cv2.imread(soubor_1)
    img_2 = cv2.imread(soubor_2)

    def img_found():
        if img_1 is None and img_2 is None:
            print("Obrázky se nenašly!")
        else:
            if img_1 is None or img_2 is None:
                print("Jeden z obrázků se nenašel!")
            else:
                print("Obrázky úspěšně přidány!")

    img_found()

    # area = img[y1:y2, x1:x2]
    area_1 = img_1
    area_2 = img_2

    # average = np.mean(area, axis=(x, x))
    average_1 = np.mean(area_1, axis=(0, 1))
    average_2 = np.mean(area_2, axis=(0, 1))

    #počítání podobnosti
    distance = np.linalg.norm(average_1 - average_2)
    max_distance = np.linalg.norm([255, 255, 255])

    similarity = (1 - distance / max_distance) * 100

    def similarity_test():
        if similarity > 99 and similarity <= 100:
            return True
        else:
            return False

    if similarity_test():
        return similarity
    else:
        return "Barva obrázků není dostatečně podobná, tolerance je 1%"

#output
print(vypocet_podobnosti("/Users/milankral/Downloads/red.png",
                        "/Users/milankral/Downloads/orange.avif"))




