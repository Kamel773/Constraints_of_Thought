import cadquery as cq

# Dimensions for the outer trapezoid
length = 0.75  # along X
width = 0.340821  # along Y
height = 0.031444  # extrusion height
left_margin = 0.117823  # offset from left along X
right_margin = 0.16366   # offset from right along X

# Calculate the X coordinates for the four corners of the outer trapezoid
x0 = 0  # leftmost
x1 = length  # rightmost
x_left_top = x0 + left_margin
x_right_top = x1 - right_margin

# The Y coordinates (assuming the base is at y=0 and the top is at y=width)
y0 = 0
y1 = width

# Define the outer trapezoid points (clockwise)
outer_points = [
    (x0, y0),                 # bottom left
    (x1, y0),                 # bottom right
    (x_right_top, y1),        # top right
    (x_left_top, y1),         # top left
]

# Offset for the hole
offset = 0.047166

# Inner trapezoid margins (increased by offset)
left_margin_inner = left_margin + offset
right_margin_inner = right_margin + offset
x_left_top_inner = x0 + left_margin_inner
x_right_top_inner = x1 - right_margin_inner

y0_inner = y0 + offset
y1_inner = y1 - offset
x0_inner = x0 + offset
x1_inner = x1 - offset

# Define the inner trapezoid points (clockwise)
inner_points = [
    (x0_inner, y0_inner),
    (x1_inner, y0_inner),
    (x_right_top_inner, y1_inner),
    (x_left_top_inner, y1_inner),
]

# Create the outer shape
result = (
    cq.Workplane("XY")
    .polyline(outer_points)
    .close()
    .extrude(height)
)

# Cut the inner trapezoidal hole
result = (
    result.faces("<Z")  # select the bottom face
    .workplane()
    .polyline(inner_points)
    .close()
    .cutBlind(height)
)

# Export the result to STL
result.val().exportStl("CoT.stl")