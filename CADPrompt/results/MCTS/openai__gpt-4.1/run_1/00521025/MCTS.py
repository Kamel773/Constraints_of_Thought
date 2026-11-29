import cadquery as cq

# Parameters
prism_length = 1.0
prism_width = 0.1
prism_height = 1.25

hole_length = 0.5
hole_width = 0.1
hole_height = 0.075

hole_bottom_padding = 0.25

# Create the main prism
prism = (
    cq.Workplane("XY")
    .rect(prism_length, prism_width)
    .extrude(prism_height)
)

# Calculate hole position (centered horizontally, offset from bottom)
hole_center_z = hole_bottom_padding + hole_height / 2  # distance from base up to hole center

hole_cut = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=hole_center_z)
    .rect(hole_length, hole_width)
    .extrude(hole_height, both=False)
)

# Subtract the hole from the main prism
result = prism.cut(hole_cut)

# Translate the result slightly for better visualization (e.g., move up and over)
result = result.translate((0, 0, prism_height/2))

# Export as STL
result.val().exportStl("MCTS.stl")