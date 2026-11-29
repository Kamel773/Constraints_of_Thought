import cadquery as cq

# Main square base
length = 0.830095
width = 0.830095
height = 0.1703531

# Inner cut (hollow)
hollow_len = 0.676879
hollow_width = 0.676879
hollow_depth = 0.105467

# Bottom circle
bottom_circ_dia = 0.327945
bottom_circ_height = 0.105467

# Top corner circles
corner_circ_dia = 0.25606
corner_circ_height = 0.094448

# Create main square base
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Hollow out with inner square (starting at top face, cutting downwards)
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .rect(hollow_len, hollow_width)
    .cutBlind(-hollow_depth)
)

# Add bottom centered circle (on bottom face, extruded upward)
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .circle(bottom_circ_dia/2)
    .extrude(bottom_circ_height)
)

# Calculate offset for corner circles
offset = (length/2 - corner_circ_dia/2 - 0.03)  # 0.03 is a small margin to avoid overlap

# Positions for the four corner circles (top face)
positions = [
    ( offset,  offset),
    ( offset, -offset),
    (-offset,  offset),
    (-offset, -offset)
]

for x, y in positions:
    result = (
        result.faces(">Z")
        .workplane(centerOption="CenterOfMass")
        .pushPoints([(x, y)])
        .circle(corner_circ_dia/2)
        .extrude(corner_circ_height)
    )

# Export to STL
result.val().exportStl("ToT.stl")