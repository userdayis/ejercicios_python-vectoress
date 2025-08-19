from eje1 import vect1
from eje2 import vect2
from eje3 import vect3

for i in range(min(len(vect1), len(vect2), len(vect3))):
    print(f"Posición {i} - {vect1[i]}, {vect2[i]}, {vect3[i]}")
