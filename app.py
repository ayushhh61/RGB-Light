
import streamlit as st

def make_color(r, g, b):
    color = f"#{r:02x}{g:02x}{b:02x}"
    return color


st.title("RGB Color Mixer")

st.write("Adjust the sliders to mix Red, Green and Blue colors.")

# RGB sliders

r = st.slider("Red", min_value=0, max_value=255, value=0)

g = st.slider("Green", min_value=0, max_value=255, value=0)

b = st.slider("Blue", min_value=0, max_value=255, value=0)


# Create color

color = make_color(r, g, b)


# Display RGB values

st.write("Red:", r)
st.write("Green:", g)
st.write("Blue:", b)

# Display hexadecimal code

st.write("Hexadecimal Color Code:", color)


# Display selected color

st.markdown(
    f"""
    <div style="
        background-color: {color};
        height: 150px;
        width: 100%;
        border-radius: 10px;
        border: 1px solid black;">
    </div>
    """,
    unsafe_allow_html=True
)
