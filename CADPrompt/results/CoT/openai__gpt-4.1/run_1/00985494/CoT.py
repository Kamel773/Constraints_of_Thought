import cadquery as cq

# Trapezium base parameters
bottom_length = 0.495408
top_length = 0.148743
height = 0.233091
width = 0.744939

# Calculate the x-offset for the top and bottom to center the trapezium
x0 = -bottom_length / 2  # leftmost bottom
x1 = bottom_length / 2   # rightmost bottom
x2 = top_length / 2      # rightmost top
x3 = -top_length / 2     # leftmost top
y0 = -height / 2         # bottom edge y
y1 = height / 2          # top edge y

# Define the 4 points of the trapezium, counter-clockwise
points = [
    (x0, y0),  # bottom left
    (x1, y0),  # bottom right
    (x2, y1),  # top right
    (x3, y1)   # top left
]

# Create the 2D trapezium and extrude to form the prism
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(width)
)

# Export to STL
result.val().exportStl("CoT.stl")
