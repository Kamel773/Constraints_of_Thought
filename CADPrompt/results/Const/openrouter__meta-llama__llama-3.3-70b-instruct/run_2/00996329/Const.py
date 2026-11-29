from cadquery import cq

# Define the width of the L-shaped bracket.
width = 0.333333
# Define the height of the L-shaped bracket.
height = 0.083333
# Calculate the length of the L-shaped bracket based on given dimensions.
length = 0.75 - height


def L_shape(width, height, length):
    # Create a sketch of an L shape with the given dimensions.
    sketch = (cq.Sketch()
                .segment((0, 0), (width, 0))
                .segment((width, 0), (width, height))
                .segment((width, height), (length, height))
                .segment((length, height), (0, 0))
                .close())
    return sketch

# Create a sketch of an L shape with the given dimensions.
sketch = L_shape(width, height, length)

# Extrude the L-shaped sketch to form the 3D bracket.
result = (cq.Workplane("XY")
            .add(sketch)
            .extrude(0.1))

# Save the result as an STL file.
result.val().exportStl("Const.stl")