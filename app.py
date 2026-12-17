import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("送你個禮物")

x = np.linspace(-2, 2, 500)
y = np.linspace(-2, 2, 500)

X, Y = np.meshgrid(x, y)

Z =(X ** 2 + Y ** 2-1) ** 3 - X ** 2 * Y ** 3 

fig, ax = plt.subplots()

plt.contour(X, Y,Z,levels=[0],colors="red")
plt.axis("equal")
plt.axis("off")

st.pyplot(fig)
