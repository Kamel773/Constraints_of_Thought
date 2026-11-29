import cadquery as cq

# Parameters
prism_length = 1.0
prism_width = 0.1
prism_height = 1.25
hole_length = 0.5
hole_width = 0.1
hole_height = 0.075
hole_bottom_padding = 0.25

# Create main prism
prism = (
    cq.Workplane("XY")
    .rect(prism_length, prism_width)
    .extrude(prism_height)
)

# Calculate position for the hole
hole_center_z = hole_bottom_padding + hole_height / 2

# Cut the hole
prism_with_hole = (
    prism.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .transformed(offset=(0, 0, hole_center_z))
    .rect(hole_length, hole_width)
    .cutBlind(hole_height)
)

# Translate the entire object slightly for better visualization
result = prism_with_hole.translate((0.5, 0, 0))

result.val().exportStl("MCTS_with_CoT.stl")