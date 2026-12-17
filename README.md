# python-heart-curve
Heart curve visualization using NumPy and Matplotlib.
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-2, 2, 500)
y = np.linspace(-2, 2, 500)

X, Y = np.meshgrid(x, y)

Z =(X ** 2 + Y ** 2) ** 3 - X ** 2 * Y ** 3 
plt.contour(X, Y,Z,levels=[0],colors="red")
plt.axis("equal")
plt.show()
