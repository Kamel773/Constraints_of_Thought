import cadquery as cq

# Main square base
length = 0.830095
width = 0.830095
height = 0.1703531

# Inner square pocket
pocket_length = 0.676879
pocket_width = 0.676879
pocket_depth = 0.105467

# Bottom center circle
bottom_circ_dia = 0.327945
bottom_circ_height = 0.105467

# Top corner circles
corner_circ_dia = 0.25606
corner_circ_height = 0.094448

# Calculate positions for corner circles
corner_offset = (length - corner_circ_dia) / 2 - 1e-6  # subtract a tiny value to keep circle fully on top
positions = [
    ( corner_offset,  corner_offset),
    (-corner_offset,  corner_offset),
    (-corner_offset, -corner_offset),
    ( corner_offset, -corner_offset)
]

# Build square base
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Cut centered square pocket from top
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .rect(pocket_length, pocket_width)
    .cutBlind(-pocket_depth)
)

# Add bottom center circle (cylinder)
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .circle(bottom_circ_dia / 2)
    .extrude(bottom_circ_height)
)

# Add four top corner circles (cylinders)
wp = result.faces(">Z").workplane(centerOption="CenterOfMass")
for x, y in positions:
    wp = wp.center(x, y).circle(corner_circ_dia / 2).extrude(corner_circ_height)
    wp = wp.center(-x, -y)  # move back to center
result = wp.parent

result.val().exportStl("MCTS_with_Const.stl")
