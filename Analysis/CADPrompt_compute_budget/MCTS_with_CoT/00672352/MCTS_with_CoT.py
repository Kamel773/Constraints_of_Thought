import cadquery as cq

# Parameters
length = 0.75
width = 0.375
height = 0.015611
hole_diameter = 0.09375
edge_padding = 0.015625

# Create base rectangle and extrude
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Calculate hole center position (top right corner, padding from edges)
hole_x = (length / 2) - edge_padding
hole_y = (width / 2) - edge_padding

# Add the hole
result = (
    result.faces('>Z')
    .workplane()
    .center(hole_x, hole_y)
    .hole(hole_diameter)
)

result.val().exportStl("MCTS_with_CoT.stl")