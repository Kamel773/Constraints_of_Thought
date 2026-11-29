import cadquery as cq

# Parameters
y_base = 1.49593  # base length (bottom)
y_top = 0.910569  # top length
height = 0.382114  # trapezoid height
x_shift = 0.026423  # shift along X
prism_width = 0.589754  # extrusion width

# Calculate the Y positions (trapezoid along Y axis, height along X)
y1 = -y_base / 2
# base at x = -height/2, top at x = +height/2
x_bot = -height / 2
x_top = height / 2
y2 = y_base / 2
y3 = y_top / 2
y4 = -y_top / 2

# Define the four points of the trapezoid (starting at bottom left, CCW)
points = [
    (x_bot, y1),   # bottom left
    (x_bot, y2),   # bottom right
    (x_top, y3),   # top right
    (x_top, y4),   # top left
]

# Shift trapezoid along X axis
points = [ (x + x_shift, y) for (x, y) in points ]

# Build and extrude
result = (
    cq.Workplane("XZ")
      .polyline(points)
      .close()
      .extrude(prism_width)
)

# Export to STL
result.val().exportStl("ToT.stl")