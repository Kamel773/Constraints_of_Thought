import cadquery as cq

# Main square dimensions
square_length = 1.1056      # along X
square_width = 1.22951      # along Y

# Small rectangle dimensions
rect_length = 1.76342       # along X (protrudes outside the square)
rect_width = 0.368852       # along Y
rect_height = 2 * rect_width # along Z (not used since it's a 2D sketch)

# Extrude thickness
extrude_depth = 0.122951

# Build the 2D profile
# Start with the main square
sketch = (
    cq.Workplane("XY")
    .rect(square_length, square_width)
)

# Calculate rectangle centers
# The left and right rectangles are centered on the Y axis (vertical centerline)
left_center_x = -square_length / 2
right_center_x = square_length / 2

# Place left rectangle (centered horizontally at the left edge)
sketch = (
    sketch
    .pushPoints([(left_center_x, 0), (right_center_x, 0)])
    .rect(rect_length, rect_width)
)

# Extrude the complete closed sketch
result = sketch.extrude(extrude_depth)

# Export as STL
result.val().exportStl("CoT_RS.stl")
