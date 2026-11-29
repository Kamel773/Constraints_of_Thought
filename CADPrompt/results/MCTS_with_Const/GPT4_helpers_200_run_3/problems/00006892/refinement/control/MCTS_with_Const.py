import cadquery as cq

# Dimensions
length = 1.5
width = 0.52105
height = 0.15789
semi_diameter = 1.701232
semi_radius = semi_diameter / 2

# Create base prism
result = cq.Workplane("XY").box(length, width, height)

# Cutout: semi-cylinder along the length, centered on the long face at Z = 0 (side of prism)
# The semi-circle is oriented so its flat side is flush with the side face at Z = 0,
# and its curved side is inside the prism, extruded along the X (length) axis through the prism

# Make the semi-circular profile
cut_profile = (
    cq.Workplane("YZ")
    .center(0, width/2)  # position at Y = width/2 (side face), Z = 0
    .moveTo(0, 0)  # start at Y = width/2, Z = 0
    .radiusArc((semi_radius, 0), semi_radius)  # semi-circle (upper arc)
    .lineTo(-semi_radius, 0)
    .close()
)

# Extrude the semi-circle along the X axis (length), matching the prism length
semi_cut = cut_profile.extrude(length, both=False)

# Move the cutout so its flat side is flush with the face at Y = width/2, and it's centered in Z
# The cutout is already at the correct Y, so just center in X and Z
semi_cut = semi_cut.translate((0, 0, 0))  # already in place

# Cut the semi-cylinder from the base prism
result = result.cut(semi_cut)

result.val().exportStl("MCTS_with_Const.stl")
