import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("送你個禮物")

# 設定初始狀態
if "step" not in st.session_state:
    st.session_state.step = 0

# 設定按鈕
if st.session_state.step == 0:
    button_text = "點我拆開禮物"
elif st.session_state.step == 1:
    button_text = "還有一個驚喜"
else:
    button_text = "重新開始"

if st.button(button_text):
    st.session_state.step = (st.session_state.step + 1) % 3
    st.rerun()

# 初始畫面
if st.session_state.step == 0:
    st.write("🎁 有個禮物想送給你！")

# 第一次：愛心
elif st.session_state.step == 1:

     x = np.linspace(-2, 2, 500)
     y = np.linspace(-2, 2, 500)

     X, Y = np.meshgrid(x, y)

     Z =(X ** 2 + Y ** 2-1) ** 3 - X ** 2 * Y ** 3 

     fig, ax = plt.subplots()

     plt.contour(X, Y,Z,levels=[0],colors="red")
     plt.axis("equal")
     plt.axis("off")

     st.pyplot(fig)
     st.write("送你一顆愛心 ❤️")

# 第二次：大便
else:

    t = np.linspace(0, 2 * np.pi, 500)

    fig, ax = plt.subplots()

    # 大便底層
    ax.fill(2 * np.cos(t),
            0.7 * np.sin(t),
            color="saddlebrown")

    # 大便中層
    ax.fill(1.5 * np.cos(t),
            0.65 * np.sin(t) + 0.8,
            color="saddlebrown")
    # 大便頂層
    ax.fill(0.9 * np.cos(t),
            0.8 * np.sin(t) + 1.6,
            color="saddlebrown")

    # 眼睛
    ax.scatter([-0.7, 0.7], [0.4, 0.4],
               color="white", s=500)

    ax.scatter([-0.7, 0.7], [0.4, 0.4],
               color="black", s=100)

    # 嘴巴
    x = np.linspace(-0.4, 0.4, 100)
    y = x**2 - 0.2

    ax.plot(x, y, color="black", linewidth=3)

    ax.set_aspect("equal")
    ax.axis("off")
    st.pyplot(fig)
    st.subheader("哈哈哈！被騙了吧！💩")
