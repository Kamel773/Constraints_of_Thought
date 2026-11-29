import cadquery as cq

# Dimensions
length = 0.75
width = 0.375
height = 0.015611
hole_diameter = 0.09375
hole_radius = hole_diameter / 2
hole_pad = 0.015625

# 1. Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Locate the hole position on the top face (top right corner)
hole_x = (length / 2) - hole_pad - hole_radius
hole_y = (width / 2) - hole_pad - hole_radius

# 3. Cut the hole through the top face
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(hole_x, hole_y)
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("MCTS.stl")