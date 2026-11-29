import cadquery as cq

# Dimensions for the outer trapezoid
length = 0.75  # horizontal length
width = 0.340821  # total width (vertical direction)
height = 0.031444  # extrusion height
left_margin = 0.117823  # left margin (base width difference)
right_margin = 0.16366   # right margin (base width difference)

# Outer trapezoid points (sketched in XY plane)
# The longer base is at y = 0 (bottom), shorter base at y = width (top)
outer_pts = [
    (0, 0),  # bottom-left corner
    (length, 0),  # bottom-right corner
    (length - right_margin, width),  # top-right corner
    (left_margin, width),  # top-left corner
]

# Create the outer trapezoid
result = (
    cq.Workplane("XY")
    .polyline(outer_pts)
    .close()
    .extrude(height)
)

# Offset for the inner trapezoidal hole
offset = 0.047166

# Calculate inner trapezoid points by offsetting from each edge
inner_pts = [
    (0 + offset, 0 + offset),  # bottom-left
    (length - offset, 0 + offset),  # bottom-right
    (length - right_margin - offset, width - offset),  # top-right
    (left_margin + offset, width - offset),  # top-left
]

# Cut the inner trapezoidal hole
result = (
    result.faces('>Z').workplane()
    .polyline(inner_pts)
    .close()
    .cutBlind(-height)
)

# Export to STL
result.val().exportStl("CoT.stl")
