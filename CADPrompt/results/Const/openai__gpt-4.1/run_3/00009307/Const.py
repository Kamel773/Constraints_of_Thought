import cadquery as cq

# Tabletop dimensions
length_tabletop = 1.5
width_tabletop = 0.32143
height_tabletop = 0.064286

# Leg dimensions
length_leg = 0.064286
width_leg = 0.32143
height_leg = 0.47129

# Create tabletop, bottom face at Z=0
# Centered at (0,0), so the bottom face is at Z=0
# CQ box uses center at (0,0,0) by default, so we move up by height_tabletop/2

# Tabletop

tabletop = (
    cq.Workplane("XY")
    .box(length_tabletop, width_tabletop, height_tabletop)
    .translate((0, 0, height_tabletop / 2))
)

# Tabletop center position
center_x_tabletop = 0.0
center_y_tabletop = 0.0

# Leg 1 (left leg) position
# It should be 1/3 of the tabletop length from the left end
# The left end x = -length_tabletop/2
# So position is: x = -length_tabletop/2 + length_tabletop/3 + length_leg/2
leg1_x = -length_tabletop / 2 + length_tabletop / 3 + length_leg / 2
leg1_y = 0.0
leg1_z = height_leg / 2  # bottom face at Z=0

leg1 = (
    cq.Workplane("XY")
    .box(length_leg, width_leg, height_leg)
    .translate((leg1_x, leg1_y, leg1_z))
)

# Leg 2 (right leg) position
# It should be 1/3 of the tabletop length from the right end
# The right end x = +length_tabletop/2
# So position is: x = +length_tabletop/2 - length_tabletop/3 - length_leg/2
leg2_x = length_tabletop / 2 - length_tabletop / 3 - length_leg / 2
leg2_y = 0.0
leg2_z = height_leg / 2  # bottom face at Z=0

leg2 = (
    cq.Workplane("XY")
    .box(length_leg, width_leg, height_leg)
    .translate((leg2_x, leg2_y, leg2_z))
)

# Union both legs and tabletop
assembly = tabletop.union(leg1).union(leg2)

# Export as STL
assembly.val().exportStl("Const.stl")