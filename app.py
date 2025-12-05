import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Matrix Transformation Web App")

st.write("""
This application performs matrix transformations including:
- Translation  
- Scaling  
- Rotation  
- Shear  
- Reflection  
""")

# Input shape (a simple triangle)
st.subheader("Original Shape Coordinates")
default_points = "0,0\n1,0\n0,1"
points_text = st.text_area("Enter points (x,y) per line:", default_points)

# Convert input to NumPy array
points = []
for line in points_text.splitlines():
    x, y = map(float, line.split(","))
    points.append([x, y])
points = np.array(points)

# Choose transformation
st.subheader("Choose Transformation")
option = st.selectbox("Transformation Type", [
    "Translation",
    "Scaling",
    "Rotation",
    "Shear",
    "Reflection"
])

# Transformation matrix builders
def translation_matrix(tx, ty):
    return np.array([[1, 0, tx],
                     [0, 1, ty],
                     [0, 0, 1]])

def scaling_matrix(sx, sy):
    return np.array([[sx, 0, 0],
                     [0, sy, 0],
                     [0, 0, 1]])

def rotation_matrix(deg):
    rad = np.radians(deg)
    return np.array([[np.cos(rad), -np.sin(rad), 0],
                     [np.sin(rad),  np.cos(rad), 0],
                     [0, 0, 1]])

def shear_matrix(shx, shy):
    return np.array([[1, shx, 0],
                     [shy, 1, 0],
                     [0, 0, 1]])

def reflection_matrix(axis):
    if axis == "x-axis":
        return np.array([[1, 0, 0],
                         [0, -1, 0],
                         [0, 0, 1]])
    elif axis == "y-axis":
        return np.array([[-1, 0, 0],
                         [0, 1, 0],
                         [0, 0, 1]])
    else:  # y = x
        return np.array([[0, 1, 0],
                         [1, 0, 0],
                         [0, 0, 1]])

# Get parameters based on selected option
if option == "Translation":
    tx = st.number_input("Translate X", value=1.0)
    ty = st.number_input("Translate Y", value=1.0)
    T = translation_matrix(tx, ty)

elif option == "Scaling":
    sx = st.number_input("Scale X", value=1.0)
    sy = st.number_input("Scale Y", value=1.0)
    T = scaling_matrix(sx, sy)

elif option == "Rotation":
    deg = st.number_input("Angle (degrees)", value=45.0)
    T = rotation_matrix(deg)

elif option == "Shear":
    shx = st.number_input("Shear X", value=0.0)
    shy = st.number_input("Shear Y", value=0.0)
    T = shear_matrix(shx, shy)

elif option == "Reflection":
    axis = st.selectbox("Select Axis", ["x-axis", "y-axis", "y = x"])
    T = reflection_matrix(axis)

# Apply transformation
points_h = np.hstack([points, np.ones((points.shape[0], 1))])
transformed = (T @ points_h.T).T

# Plotting
fig, ax = plt.subplots()
ax.plot(points[:, 0], points[:, 1], 'bo-', label="Original")
ax.plot(transformed[:, 0], transformed[:, 1], 'ro-', label="Transformed")
ax.set_aspect("equal")
ax.legend()
st.pyplot(fig)

