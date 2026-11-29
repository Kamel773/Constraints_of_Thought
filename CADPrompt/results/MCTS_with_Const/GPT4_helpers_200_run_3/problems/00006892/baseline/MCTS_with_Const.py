import cadquery as cq

# Dimensions
length = 1.5
width = 0.52105
height = 0.15789
semi_diameter = 1.701232
semi_radius = semi_diameter / 2

# Create base prism
result = cq.Workplane("XY").box(length, width, height)

# Cutout: semi-cylinder along the length, centered on one long face
# We'll cut from the center of the long face (Y = 0, Z = 0), extruding through Z

# Workplane on side face (YZ), centered at (X = -length/2, Y = 0, Z = 0)
# We'll shift the cutout so the semi-circle's diameter aligns with the face (i.e., the flat side flush with the face, curved part entering the solid)

cut_profile = (
    cq.Workplane("YZ")
    .center(0, 0)
    .moveTo(0, 0)
    .radiusArc((semi_radius, 0), semi_radius)  # semi-circle upper arc
    .lineTo(-semi_radius, 0)                  # base of semi-circle
    .close()
)

# Position the cutout: align the base of the semi-circle with the bottom of the prism (Z = -height/2)
# The center of the semi-circle is at (X = -length/2, Z = 0)
# The semi-cylinder will be extruded through the width (Y-axis)

result = result.cut(
    cut_profile
    .workplane(offset=-length/2)
    .extrude(width, both=True, combine=False)
    .translate((length/2, 0, -height/2))
)

result.val().exportStl("MCTS_with_Const.stl")