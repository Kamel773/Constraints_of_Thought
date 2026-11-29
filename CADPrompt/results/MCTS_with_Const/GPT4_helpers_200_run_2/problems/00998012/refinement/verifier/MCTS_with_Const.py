import cadquery as cq

# Dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375
l_arm_short = 0.234375
l_height = 0.328125
l_arm_long = base_length

# Create the base block, centered at (0,0,0)
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Create L profile in XY at Z = base_height/2 (top face of base)
l_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(l_arm_short, 0)
    .lineTo(l_arm_short, l_height)
    .lineTo(l_arm_long, l_height)
    .lineTo(l_arm_long, l_height - l_arm_short)
    .lineTo(l_arm_short, l_height - l_arm_short)
    .lineTo(l_arm_short, 0)
    .close()
)

# Extrude the L profile to the full width of the base
l_solid = l_profile.extrude(base_width)

# Position the L solid on top of the base, aligned at one corner (minimum X, minimum Y)
# The base's min X,Y corner is at (-base_length/2, -base_width/2)
# The L-profile is sketched at (0,0) in XY, so shift to (minX, minY) in XY,
# and Z = base_height/2 (top face) + l_height/2 (to center the extrude above base)
l_solid = l_solid.translate((-(base_length/2), -(base_width/2), base_height/2))

# Union the L solid and base so the result is a single valid solid
result = base.union(l_solid)

# Vertically center the entire structure by translating up by base_height/2
result = result.translate((0, 0, base_height/2))

result.val().exportStl("MCTS_with_Const.stl")
