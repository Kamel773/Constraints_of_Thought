import cadquery as cq

# Prism dimensions
prism_length = 1.0
prism_width = 0.1
prism_height = 1.25

# Extrude slightly (add 0.01 units to height for clarity)
slight_extrude = 0.01

# Hole dimensions
hole_length = 0.5
hole_width = 0.1  # matches prism width
hole_height = 0.075

# Padding from base
bottom_padding = 0.25

# Create the main prism
prism = (
    cq.Workplane("XY")
    .box(prism_length, prism_width, prism_height + slight_extrude, centered=(True, True, False))
)

# Compute hole position (centered horizontally, bottom padding vertically)
hole_center_z = bottom_padding + hole_height / 2

hole = (
    cq.Workplane("XY")
    .transformed(offset=(0, 0, hole_center_z))
    .box(hole_length, hole_width, hole_height, centered=(True, True, True))
)

# Cut the hole from the prism
result = prism.cut(hole)

# Translate for visualization
result = result.translate((0.5, 0, 0))

# Export to STL
result.val().exportStl("ToT.stl")