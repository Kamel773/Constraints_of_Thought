from cadquery import cq

# Define the dimensions of the L-shaped bracket
width = 0.333333
height = 0.083333
length = 0.666667  # calculated as 0.75 minus the height

# Create a sketch of an L shape with the given dimensions
def create_l_sketch(width, height):
    # Create a new sketch
    sketch = cq.Sketch()
    # Draw the vertical line of the L shape
    sketch.segment((0, 0), (0, height))
    # Draw the horizontal line of the L shape
    sketch.segment((0,0), (width, 0))
    return sketch

# Extrude the L-shaped sketch to form the 3D bracket
def create_l_bracket(width, height, length):
    # Create a new sketch
    sketch = create_l_sketch(width, height)
    # Extrude the sketch to form the 3D bracket
    bracket = (cq.Workplane("XY")
                .rect(width, height)
                .extrude(length))
    return bracket

# Create the L-shaped bracket
bracket = create_l_bracket(width, height, length)

# Save the L-shaped bracket as an STL file
bracket.val().exportStl("Const.stl")